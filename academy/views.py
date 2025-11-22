from django.shortcuts import render
from .models import Trainer, Course, Students

# Create your views here.
def home(request):
    return render(request, 'home.html')

def trainer(request):
    trianer = Trainer.objects.all()
    context = {
        'trainer': trianer
    }
    return render(request, 'trainer.html', context)

def course(request):
    course =  Course.objects.all()
    context = {
        'course': course
    }
    return render(request, 'course.html', context)

def student(request):
    students = Students.objects.all()
    context = {
        'students': students
    }
    return render(request, 'students.html', context)