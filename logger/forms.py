from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile, DecisionLog

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-input'

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['profession', 'location_context']
        widgets = {
            'profession': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g., Software Engineer, Student'}),
            'location_context': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g., Office, Remote, Urban Campus'}),
        }

class DecisionLogForm(forms.ModelForm):
    class Meta:
        model = DecisionLog
        fields = ['situation', 'decision_text', 'outcome_text', 'regret_rating']
        widgets = {
            'situation': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g., Missed deadline, Chose fast food'}),
            'decision_text': forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'placeholder': 'What was the exact micro-decision you made?'}),
            'outcome_text': forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'placeholder': 'What was the immediate result?'}),
            'regret_rating': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 10}),
        }
