from django.shortcuts import render,redirect
from .models import Survey
from django.db.models import Avg

def survey(request):
    msg=None
    if request.method=='POST':
        Survey.objects.create(
            name=request.POST['name'],
            teaching=request.POST['teaching'],
            content=request.POST['content'],
            facilities=request.POST['facilities'],
            overall=request.POST['overall'],
            comment=request.POST.get('comment',''))
        msg="Thank you for your feedback!"
    return render(request,'survey.html',{'msg':msg})

def analysis(request):
    data=Survey.objects.aggregate(
        avg_teaching=Avg('teaching'),avg_content=Avg('content'),
        avg_facilities=Avg('facilities'),avg_overall=Avg('overall'))
    dist={i:Survey.objects.filter(overall=i).count() for i in range(1,6)}
    total=Survey.objects.count()
    return render(request,'analysis.html',{'data':data,'dist':dist,'total':total})
