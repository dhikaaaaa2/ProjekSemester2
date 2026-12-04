from flask import Flask, request, redirect, url_for, render_template
from werkzeug.routing import Map, Rule

app = Flask(__name__)

USERNAME = 'Andhika'
PASSWORD = '50424130'

data = [    
    {"id": 1, "name": "Andhika", "kelas": "1IA18", "npm": "5042130", "jurusan": "informatika"},
    {"id": 2, "name": "dominic", "kelas": "1IA18", "npm": "5033333", "jurusan": "informatika"},
    {"id": 3, "name": "zaki", "kelas": "1IA18", "npm": "50424130", "jurusan": "informatika"}
]

@app.endpoint('index')
def index():
    return redirect(url_for('login'))

@app.endpoint('login')
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == USERNAME  and password == PASSWORD:
            return redirect(url_for('Sucess', user=username))
        else:
            error = 'Username atau password salah!'
    return render_template('login.html', error=error)

@app.endpoint('Sucess')
def success(user):
    return render_template('Sucess.html', user=user)

@app.endpoint('data')
def get_all_data(user):
    return render_template('data.html', data=data, user=user)

@app.endpoint('logout')
def logout():
    return redirect(url_for('login'))

url_map = Map([
    Rule('/', endpoint='index'),
    Rule('/login', endpoint='login', methods=['GET', 'POST']),
    Rule('/Sucess/<user>', endpoint='Sucess'),
    Rule('/data/<user>', endpoint='data', methods=['GET']),
    Rule('/logout', endpoint='logout')
])

for rule in url_map.iter_rules():
    app.add_url_rule(rule.rule, endpoint=rule.endpoint, view_func=app.view_functions[rule.endpoint], methods=rule.methods)
    
if __name__ == '__main__':
    app.run(debug=True, port=8080)