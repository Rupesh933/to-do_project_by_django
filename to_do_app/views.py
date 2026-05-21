from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Task

# Create your views here.


def addTask(request):
    task = request.POST['task'].strip('')
    Task.objects.create(task=task)
    return redirect('home')

def mark_done(request, pk):
    is_complete = Task.objects.get(pk=pk)
    is_complete.is_completed = True
    is_complete.save()
    return redirect('home')

def edit_task(request, pk):
    get_task = Task.objects.get(pk=pk)
    if request.method == 'POST':
        new_task = request.POST.get('task')
        get_task.task = new_task
        get_task.save()
        return redirect('home')
    else:
        context = {
            'get_task' : get_task
        }
        return render(request, 'edit_task.html', context)
    
def delete_task(request, pk):
    get_task = Task.objects.get(pk=pk)
    get_task.delete()
    return redirect('home')

def mark_undone(request, pk):
    task = Task.objects.get(pk=pk)
    task.is_completed = False
    task.save()
    return redirect('home')