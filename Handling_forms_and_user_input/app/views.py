from django.shortcuts import render,redirect
from .models import Feedback

def index(request):
    msg=None
    if request.method=='POST':
        Feedback.objects.create(
            name=request.POST['name'],email=request.POST['email'],
            subject=request.POST['subject'],message=request.POST['message'],
            rating=int(request.POST['rating']))
        msg="Feedback submitted!"
    feedbacks=Feedback.objects.all().order_by('-created_at')
    return render(request,'index.html',{'feedbacks':feedbacks,'msg':msg})
