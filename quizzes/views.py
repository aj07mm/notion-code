from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg, Count, Q
from django.utils import timezone
from django.shortcuts import get_object_or_404

from .models import Quiz, Question, Option, User, Attempt, Answer, EmailNotification
from .serializers import (
    QuizListSerializer, QuizDetailSerializer, QuizCreateSerializer,
    UserSerializer, AttemptStartSerializer, AttemptSubmitSerializer,
    AttemptResultSerializer, AttemptListSerializer, UserStatisticsSerializer,
    EmailNotificationSerializer
)
from .tasks import send_quiz_completion_email


class QuizViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Quiz management:
    - list: Get all quizzes (id, title, description)
    - retrieve: Get full quiz details with questions
    - create: Create a new quiz
    """
    queryset = Quiz.objects.all()

    def get_serializer_class(self):
        if self.action == 'list':
            return QuizListSerializer
        elif self.action == 'create':
            return QuizCreateSerializer
        return QuizDetailSerializer

    def list(self, request):
        """Get all available quizzes (id, title, description only)"""
        queryset = self.get_queryset()
        serializer = QuizListSerializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        """Get full quiz details with questions and options (no correct answers)"""
        quiz = self.get_object()
        serializer = QuizDetailSerializer(quiz)
        return Response(serializer.data)

    def create(self, request):
        """Create a new quiz with questions and options"""
        serializer = QuizCreateSerializer(data=request.data)
        if serializer.is_valid():
            quiz = serializer.save()
            return Response(
                QuizDetailSerializer(quiz).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet for User management
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=True, methods=['get'])
    def attempts(self, request, pk=None):
        """Get all quiz attempts for a specific user"""
        user = self.get_object()
        attempts = Attempt.objects.filter(user=user)
        serializer = AttemptListSerializer(attempts, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def statistics(self, request, pk=None):
        """Get aggregate statistics for a user"""
        user = self.get_object()

        attempts = Attempt.objects.filter(user=user, status='completed')
        total_attempts = attempts.count()
        completed_attempts = total_attempts

        avg_score = attempts.aggregate(Avg('score'))['score__avg'] or 0
        avg_percentage = attempts.aggregate(Avg('percentage'))['percentage__avg'] or 0

        stats_data = {
            'user': user,
            'total_attempts': total_attempts,
            'completed_attempts': completed_attempts,
            'average_score': round(avg_score, 2),
            'average_percentage': round(avg_percentage, 2)
        }

        serializer = UserStatisticsSerializer(stats_data)
        return Response(serializer.data)


class AttemptViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Quiz Attempts:
    - create: Start a new quiz attempt
    - retrieve: Get detailed results of an attempt
    - submit: Submit answers for an attempt
    """
    queryset = Attempt.objects.all()
    serializer_class = AttemptStartSerializer

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return AttemptResultSerializer
        elif self.action == 'submit':
            return AttemptSubmitSerializer
        return AttemptStartSerializer

    def create(self, request):
        """Start a new quiz attempt for a user"""
        serializer = AttemptStartSerializer(data=request.data)

        if serializer.is_valid():
            attempt = serializer.save()
            return Response(
                AttemptStartSerializer(attempt).data,
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, pk=None):
        """
        Get detailed results of a particular attempt:
        - Attempt ID, User ID, Quiz ID and title
        - Timestamp
        - Overall score
        - Question-by-question breakdown with correctness and explanations
        """
        attempt = self.get_object()
        serializer = AttemptResultSerializer(attempt)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def submit(self, request, pk=None):
        """
        Submit answers and get results with scoring and feedback.
        Triggers asynchronous email notification.
        """
        attempt = self.get_object()

        # Check if attempt is already completed
        if attempt.status == 'completed':
            return Response(
                {'error': 'This attempt has already been completed.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Validate submitted answers
        serializer = AttemptSubmitSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        answers_data = serializer.validated_data['answers']

        # Process each answer
        created_answers = []
        errors = []

        for answer_data in answers_data:
            question_id = answer_data['question_id']
            selected_option_id = answer_data['selected_option_id']

            try:
                question = Question.objects.get(id=question_id, quiz=attempt.quiz)
                selected_option = Option.objects.get(id=selected_option_id, question=question)

                # Create or update answer
                answer, created = Answer.objects.update_or_create(
                    attempt=attempt,
                    question=question,
                    defaults={'selected_option': selected_option}
                )

                created_answers.append(answer)

            except Question.DoesNotExist:
                errors.append(f"Question {question_id} does not belong to this quiz.")
            except Option.DoesNotExist:
                errors.append(f"Option {selected_option_id} is not valid for question {question_id}.")

        if errors:
            return Response(
                {'errors': errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Calculate score and update attempt
        attempt.calculate_score()
        attempt.status = 'completed'
        attempt.completed_at = timezone.now()
        attempt.save()

        # Trigger asynchronous email notification
        # Using apply_async to ensure the quiz submission doesn't fail if email service is down
        try:
            send_quiz_completion_email.apply_async(
                args=[attempt.id],
                countdown=2  # Small delay to ensure transaction is committed
            )
        except Exception as e:
            # Log the error but don't fail the submission
            print(f"Failed to queue email notification: {str(e)}")
            # Could still create the notification record for manual retry
            EmailNotification.objects.create(
                attempt=attempt,
                status='failed',
                error_message=f"Failed to queue task: {str(e)}"
            )

        # Return results
        result_serializer = AttemptResultSerializer(attempt)
        return Response(result_serializer.data, status=status.HTTP_200_OK)
