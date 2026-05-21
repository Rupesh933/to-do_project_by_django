from django.shortcuts import render
from to_do_app.models import Task

def home(request):
    tasks = Task.objects.filter(is_completed=False)
    context = {
        'tasks': tasks
    }
    print(tasks)
    return render(request, 'home.html', context)