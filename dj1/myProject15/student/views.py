from django.shortcuts import render, get_object_or_404, redirect
from .forms import Student_Form
from .models import Student


# Create your views here.
def addStudent(request):
    form = Student_Form()
    if request.method == 'POST':
        form = Student_Form(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'student_successful.html')
    return render(request, 'studentCreated.html', {'forms': form})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students':students})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'student_detail.html', {'student': student})


def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = Student_Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list',)
    else:
        return render()
        


