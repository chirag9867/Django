from django.shortcuts import render
from .form import StudentForm
from .models import Student

# Create your views here.
def studentCreate(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'student_success.html')
    return render(request , 'student_form.html', {'form': form})


# def studentList(request):
#     student = Student.objects.all()
#     return render(request, 'studentList.html', {'student': student})
