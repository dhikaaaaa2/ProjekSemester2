# from flask import Flask, request, jsonify

# app = Flask(__name__)

# data = [{
#     'id': 1,
#     'From': 'Dhika',
#     'Message': 'dimana yaaa',
#     'Status': 'success'
# }]

# @app.route('/data', methods=['GET'])
# def get_data():
#     return jsonify(data)
    
# @app.route('/data/<int:id>', methods=['PUT'])
# def update_data(id):
#     update_data = request.get_json()
#     for item in data:
#         if item['id'] == id:
#             item['From'] = update_data.get('From')
#             item['Message'] = update_data.get('Message')
#             item['Status'] = 'Updated'
#             return jsonify({'message': 'Data berhasil diperbarui'}), 200
#     return jsonify({'error': 'Data tidak ditemukkan'}), 404

# @app.route('/data', methods=['POST'])
# def create_data():
#     add_data = {
#         'id':request.json.get('id'),
#         'From':request.json.get('From'),
#         'Message':request.json.get('Message'),
#         'Status': 'success'
#     }
#     if add_data['id'] and add_data['From'] and add_data['Message']:
#         data.append(add_data)
#     else:
#         return jsonify({'error': 'Data tidak lengkap'}), 400
#     return jsonify({'message': 'Data berhasil ditambhakan'}), 200
    
# if __name__=='__main__':
#     app.run(debug=True, port=5000)



from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello Dunia'

if __name__ == '__main__':
    app.run()