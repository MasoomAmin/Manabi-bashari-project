# forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class UserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for fieldname in ['username', 'password1', 'password2']:
            self.fields[fieldname].help_text = ''


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        exclude = ("user",)
        widgets = {
            'email': forms.EmailInput(attrs={'type': 'email'}),
            'phone': forms.TextInput(attrs={'type': 'tel'}),
            'address': forms.TextInput(attrs={'type': 'text'}),
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }
