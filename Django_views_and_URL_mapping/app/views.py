from django.shortcuts import render,redirect
from .models import Question

def quiz(request):
    if request.method=='POST':
        questions=Question.objects.all()
        score=sum(1 for q in questions if request.POST.get(f'q{q.id}')==q.answer)
        request.session['score']=score
        request.session['total']=questions.count()
        return redirect('result')
    questions=Question.objects.all()
    if not questions.exists():
        # seed sample data on first run
        samples=[
            ("What does HTML stand for?","Hyper Text Markup Language","High Text Machine Language","Hyperlinks Text Mark Language","Home Tool Markup Language","a"),
            ("Which language runs in a browser?","Java","C","Python","JavaScript","d"),
            ("What does CSS stand for?","Computer Style Sheets","Cascading Style Sheets","Creative Style Sheets","Colorful Style Sheets","b"),
        ]
        for t,a,b,c,d,ans in samples:
            Question.objects.create(text=t,opt_a=a,opt_b=b,opt_c=c,opt_d=d,answer=ans)
        questions=Question.objects.all()
    return render(request,'quiz.html',{'questions':questions})

def result(request):
    score=request.session.get('score',0)
    total=request.session.get('total',0)
    return render(request,'result.html',{'score':score,'total':total,'pct':round(score/total*100) if total else 0})
