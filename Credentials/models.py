from django.db import models

# Create your models here.
class UserCredentials(models.Model):
    username = models.CharField(max_length=255)
    password = models.CharField(max_length=255)
    macpassword=models.CharField(max_length=255,null=True,blank=True)
    first_name=models.CharField(max_length=255,null=True,blank=True)
    last_name=models.CharField(max_length=255,null=True,blank=True)
    country=models.CharField(max_length=255,null=True,blank=True)
    birthday=models.DateField(max_length=255,null=True,blank=True)
    phone_number=models.CharField(max_length=255,null=True,blank=True)

    def __str__(self):
        return self.username