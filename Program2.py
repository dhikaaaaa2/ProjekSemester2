import requests

response = requests.get('http://localhost:8080/students')
print('Mengambil Seluruh Data')
print(response.json())

response = requests.get('http://localhost:8080/students/1')
print('\nMengambil Data dengan Id = 1')
print(response.json())

new_student = {'id': 4, 'name':'Asahi', 'age': 23}
response = requests.post('http://localhost:8080/students', json=new_student)
print("\nMenambahkan Data Baru ke JSON")
print(response.json())
print(" ")
response = requests.get('http://localhost:8080/students')
print(response.json())

update_student = {'name': 'Minji', 'age':'18'}
response = requests.put('http://localhost:8080/students/2', json=update_student)
print('\nMemperbarui Data pada ID = 2')
print(response.json())
print(" ")
response = requests.get('http://localhost:8080/students')
print(response.json())

response = requests.delete('http://localhost:8080/students/3')
print('\nMenghapus Data dengan ID = 3')
print(response.json())
print(" ")
response = requests.get('http://localhost:8080/students')
print(response.json())