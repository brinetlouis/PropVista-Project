from django import forms
from django.contrib.auth.forms import UserCreationForm
from property.models import User,Property,PropertyImage,ContactSeller,Support
from django.forms import PasswordInput


class SignupForm(UserCreationForm):

    class Meta:
        model=User
        fields=['username','password1','password2','phone','email','first_name','last_name']


class LoginForm(forms.Form):
    username=forms.CharField()
    password=forms.CharField(widget=PasswordInput)


class AddPropertyForm(forms.ModelForm):
    class Meta:
        model=Property
        fields=['name','description','price','category','location']
class PropertyImageForm(forms.ModelForm):
    class Meta:
        model = PropertyImage
        fields = ['image']


class ContactSellerForm(forms.ModelForm):
    class Meta:
        model=ContactSeller
        fields=['name','email','phone','message']


class SupportForm(forms.ModelForm):
    class Meta:
        model=Support
        fields='__all__'