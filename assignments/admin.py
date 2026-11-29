from django.contrib import admin
from .models import Assignment, Submission


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'due_date', 'max_marks', 'created_at']
    list_filter = ['course', 'due_date']
    search_fields = ['title', 'course__title']


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['student', 'assignment', 'submitted_at', 'grade']
    list_filter = ['assignment__course', 'submitted_at']
    search_fields = ['student__username', 'assignment__title']
