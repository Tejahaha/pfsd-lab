from flask import Flask, request, render_template_string, session, redirect, url_for
app = Flask(__name__)
app.secret_key = 'lab11key'

USERS = {
    "alice":{"password":"alice123","name":"Alice","dept":"CSE","year":3,"gpa":9.2,"email":"alice@klu.ac.in","id":"21BCE001"},
    "bob":  {"password":"bob123",  "name":"Bob",  "dept":"ECE","year":2,"gpa":8.5,"email":"bob@klu.ac.in", "id":"21BCE002"},
}

LOGIN="""<!DOCTYPE html><html><head><title>Login</title>
<style>body{display:flex;justify-content:center;margin-top:80px;font-family:Arial}
.box{width:300px;padding:30px;border:1px solid #ddd;border-radius:8px}
input{width:100%;padding:8px;margin:6px 0;box-sizing:border-box}
button{width:100%;padding:10px;background:#1976D2;color:#fff;border:none;border-radius:4px;cursor:pointer}
.err{color:red;font-size:13px}</style></head>
<body><div class="box"><h2>Login</h2>
<form method="POST">
<input name="username" placeholder="Username" required>
<input name="password" type="password" placeholder="Password" required>
<button>Login</button>
</form>{% if error %}<p class="err">{{error}}</p>{% endif %}</div></body></html>"""

PROFILE="""<!DOCTYPE html><html><head><title>Profile</title>
<style>body{font-family:Arial;display:flex;justify-content:center;margin-top:60px}
.card{width:350px;padding:30px;border:1px solid #ddd;border-radius:8px;background:#f5f5f5}
.field{margin:8px 0}.label{font-weight:bold;color:#555}
a{color:#1976D2;text-decoration:none}</style></head>
<body><div class="card">
<h2>Welcome, {{u.name}}</h2>
<div class="field"><span class="label">ID:</span> {{u.id}}</div>
<div class="field"><span class="label">Dept:</span> {{u.dept}}</div>
<div class="field"><span class="label">Year:</span> {{u.year}}</div>
<div class="field"><span class="label">GPA:</span> {{u.gpa}}</div>
<div class="field"><span class="label">Email:</span> {{u.email}}</div>
<br><a href="/logout">Logout</a></div></body></html>"""

@app.route('/',methods=['GET','POST'])
def login():
    error=None
    if request.method=='POST':
        u=request.form['username']
        p=request.form['password']
        if u in USERS and USERS[u]['password']==p:
            session['user']=u
            return redirect(url_for('profile'))
        error="Invalid credentials"
    return render_template_string(LOGIN,error=error)

@app.route('/profile')
def profile():
    if 'user' not in session: return redirect(url_for('login'))
    return render_template_string(PROFILE,u=USERS[session['user']])

@app.route('/logout')
def logout():
    session.pop('user',None)
    return redirect(url_for('login'))

if __name__=='__main__':
    app.run(debug=True)
