from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Task

# Create your views here.

def taskList(request):
    task = Task.objects.all().order_by('-createdAt')
    return render(request, 'todo/taskList.html', {'task': task})

def taskCreate(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        if title:
            Task.objects.create(title = title, description = description)
            return redirect(reverse('todo:taskList'))
        error = 'Please enter the task'
        return render(request, 'todo/taskForm.html', {'error': error})
    return render(request, 'todo/taskList.html')

def taskUpdate(request, pk):
    task = get_object_or_404(Task, pk = pk)
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        completed = request.POST.get('completed') == 'on'

        if title:
            task.title = title
            task.description = description
            task.completed = completed
            task.save()
            return redirect(reverse('todo:taskList.html'))
        return render(request, 'todo/taskForm.html', {'task': task, 'error': 'Title cannot be empty'})
    return render(request, 'todo/taskForm.html', {'task': task})

def taskDelete(request, pk):
    task = get_object_or_404(Task, pk)
    if request.method == 'POST':
        task.delete()
        return redirect(reverse('todo: taskList.html'))
    return render(request, 'todo/taskConfirmDelete.html', {'task': task})