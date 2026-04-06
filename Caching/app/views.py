from django.shortcuts import render,redirect
from django.core.cache import cache
import time

def index(request):
    # Cache demo: store timestamp for 30s
    cached=cache.get('visit_time')
    if not cached:
        cached=time.strftime("%H:%M:%S")
        cache.set('visit_time',cached,30)
        cache_status="Cached now"
    else:
        cache_status="Served from cache"

    # Session demo
    request.session['visits']=request.session.get('visits',0)+1
    ctx={
        'visits':request.session['visits'],
        'student':request.session.get('student'),
        'cached_time':cached,
        'cache_status':cache_status,
    }
    return render(request,'index.html',ctx)

def set_session(request):
    if request.method=='POST':
        request.session['student']={'name':request.POST['name'],'roll':request.POST['roll']}
    return redirect('index')

def clear_session(request):
    request.session.flush()
    return redirect('index')
