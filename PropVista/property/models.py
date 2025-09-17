from django.db import models
from django.conf import settings


class Category(models.Model):
    name=models.CharField()
    image=models.ImageField(upload_to='categories')
    description=models.TextField()
    def __str__(self):
        return self.name


class Property(models.Model):
    name=models.CharField()
    description=models.TextField()
    location=models.CharField(null=True)
    price=models.IntegerField()
    created=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='property')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='properties',null=True)

    def __str__(self):
        return self.name

class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='property_images/')

    def __str__(self):
        return f"{self.property.name} Image"


from django.contrib.auth.models import AbstractUser
from django.db import models
from random import randint
class User(AbstractUser):
    phone=models.IntegerField(default=0)
    address=models.TextField(default="")
    is_verified=models.BooleanField(default=False)
    otp=models.CharField(max_length=20, null=True, blank=True)






    def generate_otp(self):
        otp_number=str(randint(1000,9999))+str(self.id)
        self.otp=otp_number
        self.save()


class ContactSeller(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='messages')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Support(models.Model):
    name=models.CharField()
    email=models.EmailField()
    subject=models.CharField()

    def __str__(self):
        return self.name
