from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    STUDENT = 'student'
    TEACHER = 'teacher'
    ROLE_CHOICES = [(STUDENT, 'Student'), (TEACHER, 'Teacher')]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=STUDENT)
    bio = models.TextField(blank=True)
    profile_pic = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def is_teacher(self):
        return self.role == self.TEACHER

    def is_student(self):
        return self.role == self.STUDENT

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
