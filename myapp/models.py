from django.db import models

# Create your models here.

class Contact(models.Model):
    name = models.CharField(max_length=20)   #string
    email = models.EmailField()         #email
    subject = models.CharField(max_length=50)      #string
    message = models.TextField()          #text area
    
    
    def __str__(self):
        return self.name
