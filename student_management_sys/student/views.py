from django.shortcuts import render
from .models import Students
# from django.contrib import RequestResponse

# Create your views here.
def home(request):
    students = Students.objects.all()
    return render(request,'home.html',{'students':students})