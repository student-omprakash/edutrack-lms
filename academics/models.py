from django.db import models
from django.conf import settings
from courses.models import Course


class Department(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    head_of_department = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.name} ({self.code})"


class Program(models.Model):
    DEGREE_CHOICES = [
        ('B.Tech', 'Bachelor of Technology'),
        ('B.Sc', 'Bachelor of Science'),
        ('BCA', 'Bachelor of Computer Applications'),
        ('M.Tech', 'Master of Technology'),
        ('MCA', 'Master of Computer Applications'),
        ('MBA', 'Master of Business Administration'),
        ('Ph.D', 'Doctor of Philosophy'),
    ]
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='programs')
    name = models.CharField(max_length=150)
    degree_type = models.CharField(max_length=20, choices=DEGREE_CHOICES, default='B.Tech')
    duration_years = models.PositiveIntegerField(default=4)

    def __str__(self):
        return f"{self.degree_type} in {self.name}"


class Semester(models.Model):
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='semesters')
    semester_number = models.PositiveIntegerField()
    academic_year = models.CharField(max_length=20, default='2026-2027')
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ['program', 'semester_number', 'academic_year']
        ordering = ['semester_number']

    def __str__(self):
        return f"{self.program.name} - Semester {self.semester_number} ({self.academic_year})"


class StudentAcademicProfile(models.Model):
    student = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='academic_profile')
    roll_number = models.CharField(max_length=30, unique=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    program = models.ForeignKey(Program, on_delete=models.SET_NULL, null=True, blank=True)
    current_semester = models.PositiveIntegerField(default=1)
    admission_year = models.PositiveIntegerField(default=2026)

    def __str__(self):
        return f"{self.roll_number} - {self.student.get_full_name() or self.student.username}"


class Timetable(models.Model):
    DAYS_OF_WEEK = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
    ]
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='timetables')
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name='timetables', null=True, blank=True)
    day = models.CharField(max_length=10, choices=DAYS_OF_WEEK)
    start_time = models.TimeField()
    end_time = models.TimeField()
    room_number = models.CharField(max_length=50, default='Room 101')
    instructor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ['day', 'start_time']

    def __str__(self):
        return f"{self.day} {self.start_time.strftime('%H:%M')} - {self.course.title} ({self.room_number})"


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
        ('Excused', 'Excused'),
    ]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='attendances')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Present')
    remarks = models.CharField(max_length=200, blank=True)

    class Meta:
        unique_together = ['student', 'course', 'date']
        ordering = ['-date']

    def __str__(self):
        return f"{self.student.username} - {self.course.title} - {self.date}: {self.status}"


class Announcement(models.Model):
    CATEGORY_CHOICES = [
        ('Academic', 'Academic'),
        ('Exam', 'Examinations'),
        ('Hostel', 'Hostel & Residence'),
        ('Fees', 'Fees & Finance'),
        ('General', 'General Notice'),
    ]
    PRIORITY_CHOICES = [
        ('Normal', 'Normal'),
        ('High', 'High Priority'),
        ('Urgent', 'Urgent Alert'),
    ]
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='General')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='Normal')
    content = models.TextField()
    posted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.category}] {self.title}"

