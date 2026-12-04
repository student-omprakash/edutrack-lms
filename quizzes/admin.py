from django.contrib import admin
from .models import Quiz, Question, Choice, QuizAttempt, QuizAnswer, LiveQuizSession


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'time_limit', 'pass_mark', 'created_at']
    list_filter = ['course', 'created_at']
    search_fields = ['title', 'course__title']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'quiz', 'question_type', 'marks', 'order']
    list_filter = ['quiz', 'question_type']
    inlines = [ChoiceInline]


@admin.register(LiveQuizSession)
class LiveQuizSessionAdmin(admin.ModelAdmin):
    list_display = ['session_code', 'quiz', 'host', 'status', 'started_at', 'ended_at']
    list_filter = ['status', 'started_at']
    search_fields = ['session_code', 'quiz__title']


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['student', 'quiz', 'live_session', 'score', 'total_marks', 'time_taken_seconds', 'completed_at']
    list_filter = ['quiz', 'completed_at', 'auto_submitted']


admin.site.register(Choice)
admin.site.register(QuizAnswer)
