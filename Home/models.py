from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class UserContactRequest(models.Model):
    # contact_id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=50)
    email=models.EmailField()
    number=models.IntegerField()
    message=models.TextField(max_length=500)
    date = models.DateTimeField(auto_now_add=True, null=True, blank=True) 
    def __str__(self):
        return self.name

class UserJobApplication(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    linkedin = models.URLField(blank=True, null=True)
    resume = models.FileField(upload_to='')
    cover_letter = models.TextField()
    company = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    job_type = models.CharField(max_length=50)
    description = models.TextField()
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.company}"
