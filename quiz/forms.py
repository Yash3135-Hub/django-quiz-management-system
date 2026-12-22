from django import forms
from django.contrib.auth.models import User
from .models import Quiz, Question


class ProfileUpdateForm(forms.ModelForm):
    email = forms.EmailField(required=False)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']


class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ['title', 'description', 'total_questions']


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = [
            'quiz',
            'question_text',
            'option_a',
            'option_b',
            'option_c',
            'option_d',
            'correct_answer',
        ]
