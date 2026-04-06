from flask import Flask, render_template_string
app = Flask(__name__)

students = [
    {"name":"Alice","roll":"21BCE001","marks":[85,90,78,92,88]},
    {"name":"Bob",  "roll":"21BCE002","marks":[70,65,80,75,72]},
    {"name":"Charlie","roll":"21BCE003","marks":[95,98,92,96,94]},
    {"name":"Diana","roll":"21BCE004","marks":[60,55,65,58,62]},
]
for s in students:
    s["total"]=sum(s["marks"])
    s["avg"]=s["total"]/len(s["marks"])
    s["grade"]="A" if s["avg"]>=90 else "B" if s["avg"]>=75 else "C" if s["avg"]>=60 else "F"

HTML="""<!DOCTYPE html><html><head><title>Student Results</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:100%}
th,td{border:1px solid #ccc;padding:8px;text-align:center}th{background:#4CAF50;color:#fff}
tr:nth-child(even){background:#f9f9f9}.A{color:green}.F{color:red}</style></head>
<body><h2>Student Results</h2>
<table><tr><th>Name</th><th>Roll</th><th>Total</th><th>Avg</th><th>Grade</th></tr>
{% for s in students %}<tr>
<td>{{s.name}}</td><td>{{s.roll}}</td><td>{{s.total}}</td>
<td>{{s.avg|round(1)}}</td><td class="{{s.grade}}">{{s.grade}}</td>
</tr>{% endfor %}</table></body></html>"""

@app.route('/')
def results():
    return render_template_string(HTML, students=students)

if __name__=='__main__':
    app.run(debug=True)
