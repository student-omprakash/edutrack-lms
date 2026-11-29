from django import forms
from django.db import models
from .models import HostelAllocation, Room


class HostelApplicationForm(forms.ModelForm):
    class Meta:
        model = HostelAllocation
        fields = ['room', 'remarks']
        widgets = {
            'room': forms.Select(attrs={'class': 'form-select'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional: specify medical requirements or roommate preferences...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['room'].queryset = Room.objects.filter(current_occupancy__lt=models.F('capacity')).select_related('hostel')
