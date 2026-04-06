from django.shortcuts import render,redirect,get_object_or_404
from .models import Student

def index(request):
    q=request.GET.get('q','')
    students=Student.objects.filter(name__icontains=q)|Student.objects.filter(roll__icontains=q) if q else Student.objects.all()
    return render(request,'index.html',{'students':students,'q':q})

def add(request):
    if request.method=='POST':
        Student.objects.create(**{k:request.POST[k] for k in ['name','roll','dept','year','email','gpa']})
        return redirect('index')
    return render(request,'form.html',{'title':'Add Student','s':None})

def edit(request,pk):
    s=get_object_or_404(Student,pk=pk)
    if request.method=='POST':
        for k in ['name','roll','dept','year','email','gpa']: setattr(s,k,request.POST[k])
        s.save(); return redirect('index')
    return render(request,'form.html',{'title':'Edit Student','s':s})

def delete(request,pk):
    get_object_or_404(Student,pk=pk).delete()
    return redirect('index')
