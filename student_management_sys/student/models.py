from django.db import models

# Create your models here.
class Students(models.Model):
    name = models.CharField(max_length=50,null=True,blank=True)
    branch = models.CharField(max_length=20,null=True,blank=True)
    year = models.IntegerField(null=True,blank=True)
