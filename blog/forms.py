from django import forms
from django.contrib.auth.models import User
class ContactForm(forms.Form):
    name=forms.CharField(label="Name",max_length=100,required=True)
    email=forms.EmailField(label="email",required=True)
    message=forms.CharField(label="message")

class RegisterForm(forms.ModelForm):
    username=forms.CharField(label="username",max_length=100,required=True)
    email=forms.EmailField(label="email",max_length=100,required=True)
    password=forms.CharField(label="password",required=True)
    confirm_password=forms.CharField(label="confirm_password",required=True)

    class Meta:
        model = User
        fields = ['username','email','password' ]

    def clean(self):
        cleaned_data=super().clean()
        password=cleaned_data['password']
        confirm_password=cleaned_data['confirm_password']

        if password and confirm_password and password!=confirm_password:
            raise forms.ValidationError("Passwords Do not Match")

