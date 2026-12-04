from flask import Flask, request, jsonify
from werkzeug.routing import Map, Rule

app = Flask(__name__)

students = [
    {"id":1, "name": "Andhika putra", "age": 18},
    {"id":2, "name": "Jesse Pinkman", "age": 19},
    {"id":3, "name": "Dhika Gaming", "age": 19}
]

url_map = Map([
    Rule('/students', endpoint='get_students', methods=['GET']),
    Rule('/students/<int:id>', endpoint='get_student', methods=['GET']),
    Rule('/students', endpoint='create_student',methods=['POST']),
    Rule('/students/<int:id>', endpoint='update_student', methods=['PUT']),
    Rule('/students/<int:id>', endpoint='delete_student', methods=['DELETE'])
])

@app.endpoint('get_students')
def get_students():
    return jsonify(students)

@app.endpoint('get_student')
def get_student(id):
    student = [student for student in students if student["id"]==id]
    return jsonify(student)

@app.endpoint('create_student')
def create_student():
    student = {
        'id': request.json['id'],
        'name': request.json['name'],
        'age': request.json['age']
    }
    students.append(student)
    return jsonify(student)

@app.endpoint('update_student')
def update_student(id):
    student = [student for student in students if student['id']==id]
    student[0]['name']= request.json['name']
    student[0]['age']= request.json['age']
    return jsonify(student[0])

@app.endpoint('delete_student')
def delete_student(id):
    student = [student for student in students if student['id']==id]
    students.remove(student[0])
    return jsonify({'result':True})

if __name__ == '__main__':
    app.url_map = url_map
    app.run(debug=True, port=8080)