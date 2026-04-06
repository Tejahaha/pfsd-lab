from django.shortcuts import render
from django.core.mail import send_mail

def index(request):
    msg=error=None
    if request.method=='POST':
        try:
            send_mail(
                subject=request.POST['subject'],
                message=request.POST['body'],
                from_email=None,
                recipient_list=[request.POST['to']],
            )
            msg=f"Mail sent to {request.POST['to']}"
        except Exception as e:
            error=str(e)
    return render(request,'index.html',{'msg':msg,'error':error})
