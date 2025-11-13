from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .forms import *
from .models import *
# Create your views here.

def display_task(request):
    if request.method=='POST':
        todo=TodoList(request.POST)
        if todo.is_valid():
            t=todo.cleaned_data['task']
            d=todo.cleaned_data['des']
            obj=Todo(task=t,des=d)
            obj.save()
            return HttpResponse("Added Successfully")
        else:
            return HttpResponse("Invalid Task")
    todo=TodoList()
    disp=Todo.objects.all()
    return render(request,'todo.html',{'all':disp,'data':todo})

def update(request,id):
    todo=get_object_or_404(Todo, id=id)
    if request.method=='POST':
        t=request.POST.get('task')
        d=request.POST.get('des')
        todo.task=t
        todo.des=d
        todo.save()
        return HttpResponse("Updated Successfully")
    else:
        return render(request,'update.html',{'todo':todo})

def delete(request, id):
    todo = get_object_or_404(Todo,id=id)
    todo.delete()
    disp = Todo.objects.all()
    todo_form = TodoList()
    return render(request, 'todo.html', {'all': disp, 'data': todo_form})