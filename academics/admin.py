from django.contrib import admin
from .models import Department, Program, Semester, StudentAcademicProfile, Timetable, Attendance


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'head_of_department']
    search_fields = ['name', 'code']


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'degree_type', 'department', 'duration_years']
    list_filter = ['degree_type', 'department']


@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ['program', 'semester_number', 'academic_year']
    list_filter = ['academic_year', 'program']


@admin.register(StudentAcademicProfile)
class StudentAcademicProfileAdmin(admin.ModelAdmin):
    list_display = ['roll_number', 'student', 'department', 'program', 'current_semester']
    search_fields = ['roll_number', 'student__username']


@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):
    list_display = ['course', 'day', 'start_time', 'end_time', 'room_number', 'instructor']
    list_filter = ['day', 'room_number']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'date', 'status']
    list_filter = ['status', 'date', 'course']
    search_fields = ['student__username', 'course__title']
