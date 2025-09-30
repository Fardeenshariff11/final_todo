from django.shortcuts import render, redirect
from todo.models import Task

def home(request):
    task = Task.objects.filter(is_completed=False)
    context = {
        'task': task,
    }
    return render(request, 'home.html', context)
from django.shortcuts import render




def addTask(request):
    # your code to add task
    return redirect('home')  # or wherever

