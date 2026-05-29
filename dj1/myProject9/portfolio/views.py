from django.shortcuts import render
from .models import Student

# Create your views here.
def studentList(request):
    students = Student.objects.all()
    return render(request, 'portfolio/studentList.html', {'students': students})
