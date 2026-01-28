"""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User





class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = [
            
            'first_name',
            'last_name',
            'email',
            'birthdate',
            'phone',
            'password1',
            'password2',
        ]"""
"""
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django import forms

User = get_user_model()

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            'email',
            'first_name',
            'last_name',
            'birthdate',
            'phone',
            'password1',
            'password2',
        ]

    # ✅ EMAIL DUPLICATE CHECK
    def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists")

        return email

    def save(self, commit=True):
        user = super().save(commit=False)

        # email → username
        user.username = self.cleaned_data['email']
        user.email = self.cleaned_data['email']

        if commit:
            user.save()
        return user
    """
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Profile

class RegisterForm(UserCreationForm):
    birthdate = forms.DateField(required=False)
    phone = forms.CharField(required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit)
        Profile.objects.filter(user=user).update(
            birthdate=self.cleaned_data.get('birthdate'),
            phone=self.cleaned_data.get('phone')
        )
        return user