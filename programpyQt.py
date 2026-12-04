import sys
import requests
from PyQt5.QtWidgets import *

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('PyQt with Flask')
        self.setGeometry(400, 300, 600, 100)

        layout = QVBoxLayout()
        layout_2 = QHBoxLayout()

        self.label = QLabel('Klik Button untuk mendapatkan data dari Flask', self)
        layout.addWidget(self.label)

        self.text = QTextBrowser()
        layout.addWidget(self.text)

        self.button_get = QPushButton('Ambil data', self)
        self.button_get.clicked.connect(self.get_data)
        layout.addWidget(self.button_get)

        self.label_update = QLabel('Update / Tambahkan Pesan:', self)
        layout.addWidget(self.label_update)

        self.input_id = QLineEdit(self)
        self.input_id.setPlaceholderText('Enter Id')
        layout.addWidget(self.input_id)

        self.input_username = QLineEdit(self)
        self.input_username.setPlaceholderText('Enter username')
        layout.addWidget(self.input_username)

        self.input_message = QLineEdit(self)
        self.input_message.setPlaceholderText('Enter message')
        layout.addWidget(self.input_message)

        self.button_add = QPushButton('Tambahkan Data', self)
        self.button_add.clicked.connect(self.add_data)
        layout_2.addWidget(self.button_add)

        self.button_update = QPushButton('Update Data', self)
        self.button_update.clicked.connect(self.update_data)
        layout_2.addWidget(self.button_update)

        layout.addLayout(layout_2)
        self.setLayout(layout)

    def get_data(self):
        try:
            response = requests.get('http://127.0.0.1:5000/data')
            data = response.json()
            display = ''
            for item in data:
                display += f"ID: {item['id']}\nFrom: {item['From']}\nMessage: {item['Message']}\nStatus: {item['Status']}\n\n"

            self.text.setText(display)
        except Exception as e:
            self.label.setText("Error: " + str(e))

    def update_data(self):
        new_message = {
            "From": self.input_username.text(),
            "Message": self.input_message.text(),
        }
        id = self.input_id.text()
        if  new_message["From"] and new_message["Message"]:
            try:
                id = int(self.input_id.text())
                response = requests.put(f'http://127.0.0.1:5000/data/{id}', json=new_message)
                if response.status_code == 200:
                    self.label.setText("Data berhasil diperbarui")
                else:
                    self.label.setText("Gagal memperbarui data..")
            except Exception as e:
                self.label.setText("Error: " + str(e))
        else:
            self.label.setText("Masukkan data untuk diperbarui..")

    def add_data(self):
        id = self.input_id.text()
        username = self.input_username.text()
        message = self.input_message.text()

        if id and username and message:
            try:
                add_data = {
                    "id": int(id),
                    "From": username,
                    "Message": message,
                }
                response = requests.post('http://127.0.0.1:5000/data', json=add_data)
                if response.status_code == 200:
                    self.label.setText("Data berhasil ditambahkan!")
                else:
                    self.label.setText("Gagal menambahkan data..")
            except Exception as e:
                self.label.setText("Error: " + str(e))
        else:
            self.label.setText("Masukkan data!")

if __name__== "__main__":
    app = QApplication(sys.argv)
    ex = App()
    ex.show()
    sys.exit(app.exec_())