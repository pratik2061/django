from django.shortcuts import render
from .models import todo
from django.shortcuts import get_object_or_404

# Create your views here.

def home(request):
    todoData= todo.objects.all()  
    # list
    return render(request,'home.html',{ 'data': todoData})

def details(request , task_id):
    taskData = get_object_or_404(todo, pk=task_id )
    return render(request , 'details.html', {'todo':taskData})
