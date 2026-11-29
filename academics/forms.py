from django import forms
from .models import Department, Program, Semester, Timetable, Attendance, StudentAcademicProfile


class TimetableForm(forms.ModelForm):
    class Meta:
        model = Timetable
        fields = ['course', 'semester', 'day', 'start_time', 'end_time', 'room_number', 'instructor']
        widgets = {
            'course': forms.Select(attrs={'class': 'form-select'}),
            'semester': forms.Select(attrs={'class': 'form-select'}),
            'day': forms.Select(attrs={'class': 'form-select'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'room_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Lab 204 or Hall A'}),
            'instructor': forms.Select(attrs={'class': 'form-select'}),
        }


class AcademicProfileForm(forms.ModelForm):
    class Meta:
        model = StudentAcademicProfile
        fields = ['roll_number', 'department', 'program', 'current_semester', 'admission_year']
        widgets = {
            'roll_number': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.Select(attrs={'class': 'form-select'}),
            'program': forms.Select(attrs={'class': 'form-select'}),
            'current_semester': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 8}),
            'admission_year': forms.NumberInput(attrs={'class': 'form-control'}),
        }
