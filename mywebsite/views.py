from django.shortcuts import render, HttpResponse
from .models import TodoItem

def home(request):
    return render(request, 'home.html')

def base(request):
    return render(request, 'base.html')

def todo(request):
    items = TodoItem.objects.all()
    return render(request, 'todo.html', {"todo_items": items})
    