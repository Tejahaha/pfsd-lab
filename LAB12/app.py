from flask import Flask, request, render_template_string, session, redirect, url_for
app = Flask(__name__)
app.secret_key = 'lab12key'

# In-memory store
db = {}

CSS="<style>body{font-family:Arial;display:flex;justify-content:center;margin-top:60px}.box{width:340px;padding:30px;border:1px solid #ddd;border-radius:8px}input,select{width:100%;padding:8px;margin:5px 0;box-sizing:border-box}button{width:100%;padding:10px;background:#e53935;color:#fff;border:none;border-radius:4px;cursor:pointer}a{color:#e53935}.msg{color:green;font-size:13px}.err{color:red;font-size:13px}h2{color:#e53935}</style>"

REG=CSS+"""<div class="box"><h2>KL Samyak - Register</h2>
<form method="POST">
<input name="name" placeholder="Full Name" required>
<input name="email" placeholder="Email" required>
<input name="rollno" placeholder="Roll No" required>
<select name="dept"><option>CSE</option><option>ECE</option><option>EEE</option><option>MECH</option></select>
<input name="event" placeholder="Event Name" required>
<input name="password" type="password" placeholder="Password" required>
<button>Register</button>
</form>{% if msg %}<p class="{{cls}}">{{msg}}</p>{% endif %}
<p>Already registered? <a href="/login">Login</a></p></div>"""

LOGIN=CSS+"""<div class="box"><h2>KL Samyak - Login</h2>
<form method="POST">
<input name="email" placeholder="Email" required>
<input name="password" type="password" placeholder="Password" required>
<button>Login</button>
</form>{% if error %}<p class="err">{{error}}</p>{% endif %}
<p>New? <a href="/">Register</a></p></div>"""

DASH=CSS+"""<div class="box"><h2>Welcome, {{u.name}}!</h2>
<p><b>Roll:</b> {{u.rollno}}</p>
<p><b>Dept:</b> {{u.dept}}</p>
<p><b>Event:</b> {{u.event}}</p>
<p><b>Email:</b> {{u.email}}</p>
<br><a href="/logout">Logout</a></div>"""

@app.route('/',methods=['GET','POST'])
def register():
    msg=cls=None
    if request.method=='POST':
        email=request.form['email']
        if email in db:
            msg="Email already registered"; cls="err"
        else:
            db[email]={k:request.form[k] for k in ['name','email','rollno','dept','event','password']}
            msg="Registered successfully! Please login."; cls="msg"
    return render_template_string(REG,msg=msg,cls=cls)

@app.route('/login',methods=['GET','POST'])
def login():
    error=None
    if request.method=='POST':
        e=request.form['email']; p=request.form['password']
        if e in db and db[e]['password']==p:
            session['user']=e
            return redirect(url_for('dashboard'))
        error="Invalid credentials"
    return render_template_string(LOGIN,error=error)

@app.route('/dashboard')
def dashboard():
    if 'user' not in session: return redirect(url_for('login'))
    return render_template_string(DASH,u=db[session['user']])

@app.route('/logout')
def logout():
    session.pop('user',None); return redirect(url_for('login'))

if __name__=='__main__':
    app.run(debug=True)
