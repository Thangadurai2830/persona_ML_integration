from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    name = forms.CharField(max_length=100, required=True, label="Full Name")
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15, required=True, label="Phone Number")
    age = forms.IntegerField(required=True, label="Age")
    gender = forms.ChoiceField(choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')], required=True)

    class Meta:
        model = CustomUser
        fields = ("username", "name", "email", "phone", "age", "gender", "password1", "password2")

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, label="Username")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")

class PredictionForm(forms.Form):
    age = forms.IntegerField(label="Age")
    gender = forms.ChoiceField(choices=[('Male', 'Male'), ('Female', 'Female')])
    income = forms.FloatField(label="Annual Income (in thousands)")
    spending_score = forms.FloatField(label="Spending Score (1-100)")

class FileSendForm(forms.Form):
    receiver_username = forms.CharField(max_length=150, label="Receiver Username")
    file = forms.FileField(label="Select a file")