from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from decimal import Decimal
from .models import Quiz, Question, Option, User, Attempt, Answer, EmailNotification
from .tasks import send_quiz_completion_email


class QuizModelTests(TestCase):
    """Test Quiz model functionality"""

    def setUp(self):
        self.quiz = Quiz.objects.create(
            title='Test Quiz',
            description='Test Description'
        )

    def test_quiz_creation(self):
        """Test that a quiz can be created"""
        self.assertEqual(self.quiz.title, 'Test Quiz')
        self.assertEqual(self.quiz.description, 'Test Description')

    def test_quiz_question_count(self):
        """Test question_count property"""
        self.assertEqual(self.quiz.question_count, 0)

        Question.objects.create(
            quiz=self.quiz,
            text='Question 1',
            explanation='Explanation 1',
            order=1
        )
        self.assertEqual(self.quiz.question_count, 1)


class AttemptScoringTests(TestCase):
    """Test quiz attempt scoring logic"""

    def setUp(self):
        self.user = User.objects.create(
            name='Test User',
            email='test@example.com'
        )
        self.quiz = Quiz.objects.create(
            title='Test Quiz',
            description='Test Description'
        )

        # Create questions and options
        self.q1 = Question.objects.create(
            quiz=self.quiz,
            text='Question 1',
            explanation='Explanation 1',
            order=1
        )
        self.q1_correct = Option.objects.create(
            question=self.q1,
            text='Correct Answer',
            is_correct=True,
            order=1
        )
        self.q1_wrong = Option.objects.create(
            question=self.q1,
            text='Wrong Answer',
            is_correct=False,
            order=2
        )

        self.q2 = Question.objects.create(
            quiz=self.quiz,
            text='Question 2',
            explanation='Explanation 2',
            order=2
        )
        self.q2_correct = Option.objects.create(
            question=self.q2,
            text='Correct Answer',
            is_correct=True,
            order=1
        )

    def test_calculate_score_all_correct(self):
        """Test scoring with all correct answers"""
        attempt = Attempt.objects.create(user=self.user, quiz=self.quiz)

        Answer.objects.create(
            attempt=attempt,
            question=self.q1,
            selected_option=self.q1_correct
        )
        Answer.objects.create(
            attempt=attempt,
            question=self.q2,
            selected_option=self.q2_correct
        )

        score = attempt.calculate_score()

        self.assertEqual(score, 2)
        self.assertEqual(attempt.total_questions, 2)
        self.assertEqual(attempt.percentage, Decimal('100.00'))

    def test_calculate_score_partial_correct(self):
        """Test scoring with some correct answers"""
        attempt = Attempt.objects.create(user=self.user, quiz=self.quiz)

        Answer.objects.create(
            attempt=attempt,
            question=self.q1,
            selected_option=self.q1_correct
        )
        Answer.objects.create(
            attempt=attempt,
            question=self.q2,
            selected_option=self.q2_correct
        )

        # Change one answer to wrong
        answer = Answer.objects.get(attempt=attempt, question=self.q1)
        answer.selected_option = self.q1_wrong
        answer.save()

        score = attempt.calculate_score()

        self.assertEqual(score, 1)
        self.assertEqual(attempt.total_questions, 2)
        self.assertEqual(attempt.percentage, Decimal('50.00'))

    def test_calculate_score_all_wrong(self):
        """Test scoring with all wrong answers"""
        attempt = Attempt.objects.create(user=self.user, quiz=self.quiz)

        Answer.objects.create(
            attempt=attempt,
            question=self.q1,
            selected_option=self.q1_wrong
        )

        score = attempt.calculate_score()

        self.assertEqual(score, 0)
        self.assertEqual(attempt.percentage, Decimal('0.00'))


class FeedbackCalculationTests(TestCase):
    """Test feedback message generation based on score"""

    def setUp(self):
        self.user = User.objects.create(
            name='Test User',
            email='test@example.com'
        )
        self.quiz = Quiz.objects.create(
            title='Test Quiz',
            description='Test Description'
        )
        self.attempt = Attempt.objects.create(user=self.user, quiz=self.quiz)

    def test_feedback_high_score(self):
        """Test feedback for score >= 80%"""
        self.attempt.score = 8
        self.attempt.total_questions = 10
        self.attempt.percentage = Decimal('80.00')
        self.attempt.save()

        feedback = self.attempt.get_feedback()
        self.assertIn('Excellent', feedback)

    def test_feedback_medium_score(self):
        """Test feedback for score between 60-79%"""
        self.attempt.score = 7
        self.attempt.total_questions = 10
        self.attempt.percentage = Decimal('70.00')
        self.attempt.save()

        feedback = self.attempt.get_feedback()
        self.assertIn('Good job', feedback)

    def test_feedback_low_score(self):
        """Test feedback for score < 60%"""
        self.attempt.score = 5
        self.attempt.total_questions = 10
        self.attempt.percentage = Decimal('50.00')
        self.attempt.save()

        feedback = self.attempt.get_feedback()
        self.assertIn('Keep learning', feedback)


class AnswerModelTests(TestCase):
    """Test Answer model auto-correct functionality"""

    def setUp(self):
        self.user = User.objects.create(
            name='Test User',
            email='test@example.com'
        )
        self.quiz = Quiz.objects.create(
            title='Test Quiz',
            description='Test Description'
        )
        self.attempt = Attempt.objects.create(user=self.user, quiz=self.quiz)

        self.question = Question.objects.create(
            quiz=self.quiz,
            text='Test Question',
            explanation='Test Explanation',
            order=1
        )
        self.correct_option = Option.objects.create(
            question=self.question,
            text='Correct',
            is_correct=True,
            order=1
        )
        self.wrong_option = Option.objects.create(
            question=self.question,
            text='Wrong',
            is_correct=False,
            order=2
        )

    def test_answer_auto_correct_marking(self):
        """Test that Answer automatically sets is_correct based on selected option"""
        correct_answer = Answer.objects.create(
            attempt=self.attempt,
            question=self.question,
            selected_option=self.correct_option
        )
        self.assertTrue(correct_answer.is_correct)

        wrong_answer = Answer.objects.create(
            attempt=Attempt.objects.create(user=self.user, quiz=self.quiz),
            question=self.question,
            selected_option=self.wrong_option
        )
        self.assertFalse(wrong_answer.is_correct)


class QuizAPITests(APITestCase):
    """Test Quiz API endpoints"""

    def setUp(self):
        self.quiz = Quiz.objects.create(
            title='Test Quiz',
            description='Test Description'
        )
        self.question = Question.objects.create(
            quiz=self.quiz,
            text='Test Question',
            explanation='Test Explanation',
            order=1
        )
        self.option = Option.objects.create(
            question=self.question,
            text='Test Option',
            is_correct=True,
            order=1
        )

    def test_list_quizzes(self):
        """Test GET /api/quizzes/ returns quiz list"""
        response = self.client.get('/api/quizzes/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'Test Quiz')

    def test_retrieve_quiz_detail(self):
        """Test GET /api/quizzes/{id}/ returns full quiz details"""
        response = self.client.get(f'/api/quizzes/{self.quiz.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Test Quiz')
        self.assertEqual(len(response.data['questions']), 1)

    def test_quiz_detail_hides_correct_answers(self):
        """Test that quiz detail endpoint does not expose correct answers"""
        response = self.client.get(f'/api/quizzes/{self.quiz.id}/')
        options = response.data['questions'][0]['options']
        for option in options:
            self.assertNotIn('is_correct', option)


class AttemptAPITests(APITestCase):
    """Test Attempt API endpoints"""

    def setUp(self):
        self.user = User.objects.create(
            name='Test User',
            email='test@example.com'
        )
        self.quiz = Quiz.objects.create(
            title='Test Quiz',
            description='Test Description'
        )
        self.question = Question.objects.create(
            quiz=self.quiz,
            text='Test Question',
            explanation='Test Explanation',
            order=1
        )
        self.correct_option = Option.objects.create(
            question=self.question,
            text='Correct',
            is_correct=True,
            order=1
        )

    def test_start_attempt(self):
        """Test POST /api/attempts/ starts a new attempt"""
        data = {
            'user': self.user.id,
            'quiz': self.quiz.id
        }
        response = self.client.post('/api/attempts/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['status'], 'in_progress')

    def test_submit_attempt(self):
        """Test POST /api/attempts/{id}/submit/ submits answers"""
        attempt = Attempt.objects.create(user=self.user, quiz=self.quiz)

        data = {
            'answers': [
                {
                    'question_id': self.question.id,
                    'selected_option_id': self.correct_option.id
                }
            ]
        }
        response = self.client.post(f'/api/attempts/{attempt.id}/submit/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'completed')
        self.assertEqual(response.data['score'], 1)


class UserStatisticsTests(APITestCase):
    """Test user statistics calculation"""

    def setUp(self):
        self.user = User.objects.create(
            name='Test User',
            email='test@example.com'
        )
        self.quiz = Quiz.objects.create(
            title='Test Quiz',
            description='Test Description'
        )

    def test_user_statistics(self):
        """Test GET /api/users/{id}/statistics/ returns correct stats"""
        # Create completed attempts
        for i in range(3):
            attempt = Attempt.objects.create(
                user=self.user,
                quiz=self.quiz,
                status='completed',
                score=i + 1,
                total_questions=5,
                percentage=Decimal((i + 1) * 20)
            )

        response = self.client.get(f'/api/users/{self.user.id}/statistics/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['total_attempts'], 3)
        self.assertEqual(response.data['completed_attempts'], 3)
