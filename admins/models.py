from django.db import models

class UserRegisterTable(models.Model):
    username = models.CharField(max_length=20)
    email = models.EmailField(max_length=50)
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=10)
    address = models.CharField(max_length=20)
    is_active = models.BooleanField(default=False)