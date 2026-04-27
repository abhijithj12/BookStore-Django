from django import forms
from .models import Book
from django.contrib.auth.models import User

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput) # blur the password input in the form

    class Meta:
        model = User
        fields = ['username', 'email', 'password'] 
        

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__' 

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

