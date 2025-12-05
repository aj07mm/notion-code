from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class User(models.Model):
    """Custom user model for quiz participants"""
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.email})"


class Quiz(models.Model):
    """Quiz model containing title and description"""
    title = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Quizzes"

    def __str__(self):
        return self.title

    @property
    def question_count(self):
        return self.questions.count()


class Question(models.Model):
    """Question model with rich text support"""
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    explanation = models.TextField(help_text="Explanation shown after answering")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.quiz.title} - Q{self.order}"


class Option(models.Model):
    """Multiple choice option for a question"""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.TextField()
    is_correct = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.question} - Option {self.order}"


class Attempt(models.Model):
    """Quiz attempt by a user"""
    STATUS_CHOICES = [
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='in_progress')
    score = models.IntegerField(null=True, blank=True, validators=[MinValueValidator(0)])
    total_questions = models.IntegerField(default=0)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-started_at']

    def __str__(self):
        return f"{self.user.name} - {self.quiz.title} ({self.status})"

    def calculate_score(self):
        """Calculate the score based on correct answers"""
        correct_answers = self.answers.filter(
            selected_option__is_correct=True
        ).count()
        self.score = correct_answers
        self.total_questions = self.answers.count()
        if self.total_questions > 0:
            self.percentage = (self.score / self.total_questions) * 100
        else:
            self.percentage = 0
        self.save()
        return self.score

    def get_feedback(self):
        """Generate contextual performance feedback based on score percentage"""
        if self.percentage is None:
            return "Complete the quiz to get feedback."

        if self.percentage >= 80:
            return "Excellent work! You have a strong understanding of AI development concepts."
        elif self.percentage >= 60:
            return "Good job! You're getting there. Review the explanations to strengthen your knowledge."
        else:
            return "Keep learning! Review the material and try again to improve your understanding."


class Answer(models.Model):
    """User's answer to a specific question in an attempt"""
    attempt = models.ForeignKey(Attempt, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.ForeignKey(Option, on_delete=models.CASCADE)
    is_correct = models.BooleanField(default=False)
    answered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['answered_at']
        unique_together = ['attempt', 'question']

    def __str__(self):
        return f"{self.attempt} - {self.question}"

    def save(self, *args, **kwargs):
        """Automatically set is_correct based on selected option"""
        self.is_correct = self.selected_option.is_correct
        super().save(*args, **kwargs)


class EmailNotification(models.Model):
    """Track email notifications sent for quiz completions"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
    ]

    attempt = models.OneToOneField(Attempt, on_delete=models.CASCADE, related_name='email_notification')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    error_message = models.TextField(null=True, blank=True)
    retry_count = models.IntegerField(default=0)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Email for {self.attempt} - {self.status}"
