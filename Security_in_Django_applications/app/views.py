from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from django.views.decorators.http import require_http_methods
from django.utils.html import escape
import re

USERS = {}  # in-memory store for demo

def login_required_demo(view_func):
    """Custom auth guard decorator demo."""
    def wrapper(request, *args, **kwargs):
        if not request.session.get('user'):
            return redirect('login')
        return view_func(request, *args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper

def register(request):
    error = msg = None
    if request.method == 'POST':
        username = escape(request.POST.get('username', '').strip())
        password = request.POST.get('password', '')
        if not re.match(r'^[a-zA-Z0-9_]{3,20}$', username):
            error = "Username: 3-20 alphanumeric chars only"
        elif len(password) < 8:
            error = "Password must be at least 8 characters"
        elif username in USERS:
            error = "Username already taken"
        else:
            USERS[username] = make_password(password)
            msg = f"Registered! Stored hash: {USERS[username][:40]}..."
    return render(request, 'register.html', {'error': error, 'msg': msg})

@require_http_methods(["GET", "POST"])
def login(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        hashed = USERS.get(username)
        if hashed and check_password(password, hashed):
            request.session['user'] = username
            return redirect('dashboard')
        error = "Invalid credentials"
    return render(request, 'login.html', {'error': error})

@login_required_demo
def dashboard(request):
    return render(request, 'dashboard.html', {'user': request.session['user']})

def logout(request):
    request.session.flush()
    return redirect('login')

def csrf_demo(request):
    msg = None
    if request.method == 'POST':
        msg = f"CSRF-protected POST accepted. Data: {escape(request.POST.get('data', ''))}"
    return render(request, 'csrf_demo.html', {'msg': msg})
