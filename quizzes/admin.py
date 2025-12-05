from django.contrib import admin
from .models import User, Quiz, Question, Option, Attempt, Answer, EmailNotification


class OptionInline(admin.TabularInline):
    model = Option
    extra = 1
    fields = ['text', 'is_correct', 'order']


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 0
    fields = ['text', 'explanation', 'order']


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'question_count', 'created_at']
    search_fields = ['title', 'description']
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['quiz', 'text', 'order']
    list_filter = ['quiz']
    search_fields = ['text']
    inlines = [OptionInline]


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):
    list_display = ['question', 'text', 'is_correct', 'order']
    list_filter = ['is_correct', 'question__quiz']
    search_fields = ['text']


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at']
    search_fields = ['name', 'email']


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'status', 'score', 'percentage', 'started_at', 'completed_at']
    list_filter = ['status', 'quiz']
    search_fields = ['user__name', 'quiz__title']
    readonly_fields = ['score', 'percentage', 'started_at', 'completed_at']


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['attempt', 'question', 'selected_option', 'is_correct', 'answered_at']
    list_filter = ['is_correct', 'attempt__quiz']
    search_fields = ['attempt__user__name', 'question__text']


@admin.register(EmailNotification)
class EmailNotificationAdmin(admin.ModelAdmin):
    list_display = ['attempt', 'status', 'created_at', 'sent_at', 'retry_count']
    list_filter = ['status']
    readonly_fields = ['created_at', 'sent_at']
