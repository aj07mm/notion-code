from rest_framework import serializers
from .models import Quiz, Question, Option, User, Attempt, Answer, EmailNotification


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'created_at']
        read_only_fields = ['id', 'created_at']


class OptionSerializer(serializers.ModelSerializer):
    """Serializer for Option model"""
    class Meta:
        model = Option
        fields = ['id', 'text', 'order']


class OptionDetailSerializer(serializers.ModelSerializer):
    """Serializer for Option with correct answer (for results)"""
    class Meta:
        model = Option
        fields = ['id', 'text', 'is_correct', 'order']


class QuestionSerializer(serializers.ModelSerializer):
    """Serializer for Question model (without correct answers)"""
    options = OptionSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'options', 'order']


class QuestionDetailSerializer(serializers.ModelSerializer):
    """Serializer for Question with explanation (for results)"""
    options = OptionDetailSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'explanation', 'options', 'order']


class QuizListSerializer(serializers.ModelSerializer):
    """Serializer for Quiz list (id, title, description only)"""
    question_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'question_count', 'created_at']
        read_only_fields = ['id', 'created_at']


class QuizDetailSerializer(serializers.ModelSerializer):
    """Serializer for Quiz detail with questions and options (no correct answers)"""
    questions = QuestionSerializer(many=True, read_only=True)
    question_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'questions', 'question_count', 'created_at']
        read_only_fields = ['id', 'created_at']


class QuizCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a new Quiz"""
    questions = serializers.ListField(
        child=serializers.DictField(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'questions', 'created_at']
        read_only_fields = ['id', 'created_at']

    def create(self, validated_data):
        questions_data = validated_data.pop('questions', [])
        quiz = Quiz.objects.create(**validated_data)

        for question_data in questions_data:
            options_data = question_data.pop('options', [])
            question = Question.objects.create(
                quiz=quiz,
                text=question_data.get('text'),
                explanation=question_data.get('explanation', ''),
                order=question_data.get('order', 0)
            )

            for option_data in options_data:
                Option.objects.create(
                    question=question,
                    text=option_data.get('text'),
                    is_correct=option_data.get('is_correct', False),
                    order=option_data.get('order', 0)
                )

        return quiz


class AttemptStartSerializer(serializers.ModelSerializer):
    """Serializer for starting a new quiz attempt"""
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    quiz = serializers.PrimaryKeyRelatedField(queryset=Quiz.objects.all())
    quiz_details = QuizDetailSerializer(source='quiz', read_only=True)

    class Meta:
        model = Attempt
        fields = ['id', 'user', 'quiz', 'quiz_details', 'status', 'started_at']
        read_only_fields = ['id', 'status', 'started_at']


class AnswerSubmissionSerializer(serializers.Serializer):
    """Serializer for submitting answers"""
    question_id = serializers.IntegerField()
    selected_option_id = serializers.IntegerField()


class AnswerDetailSerializer(serializers.ModelSerializer):
    """Serializer for Answer with question details"""
    question = QuestionDetailSerializer(read_only=True)
    selected_option = OptionDetailSerializer(read_only=True)

    class Meta:
        model = Answer
        fields = ['id', 'question', 'selected_option', 'is_correct', 'answered_at']


class AttemptSubmitSerializer(serializers.Serializer):
    """Serializer for submitting a quiz attempt"""
    answers = AnswerSubmissionSerializer(many=True)

    def validate_answers(self, answers):
        """Validate that all answers belong to the same quiz"""
        if not answers:
            raise serializers.ValidationError("At least one answer is required.")
        return answers


class AttemptResultSerializer(serializers.ModelSerializer):
    """Serializer for quiz attempt results"""
    user = UserSerializer(read_only=True)
    quiz = QuizListSerializer(read_only=True)
    answers = AnswerDetailSerializer(many=True, read_only=True)
    feedback = serializers.SerializerMethodField()

    class Meta:
        model = Attempt
        fields = [
            'id', 'user', 'quiz', 'status', 'score', 'total_questions',
            'percentage', 'feedback', 'started_at', 'completed_at', 'answers'
        ]

    def get_feedback(self, obj):
        return obj.get_feedback()


class AttemptListSerializer(serializers.ModelSerializer):
    """Serializer for listing attempts"""
    quiz_title = serializers.CharField(source='quiz.title', read_only=True)

    class Meta:
        model = Attempt
        fields = [
            'id', 'quiz_title', 'status', 'score', 'total_questions',
            'percentage', 'started_at', 'completed_at'
        ]


class UserStatisticsSerializer(serializers.Serializer):
    """Serializer for user statistics"""
    user = UserSerializer(read_only=True)
    total_attempts = serializers.IntegerField()
    completed_attempts = serializers.IntegerField()
    average_score = serializers.DecimalField(max_digits=5, decimal_places=2)
    average_percentage = serializers.DecimalField(max_digits=5, decimal_places=2)


class EmailNotificationSerializer(serializers.ModelSerializer):
    """Serializer for email notifications"""
    class Meta:
        model = EmailNotification
        fields = ['id', 'attempt', 'status', 'created_at', 'sent_at', 'error_message', 'retry_count']
        read_only_fields = ['id', 'created_at']
