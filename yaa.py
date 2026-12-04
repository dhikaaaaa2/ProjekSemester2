import sys
from PyQt5.QtWidgets import *

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.create_layout()

    def create_layout(self): 
        self.layout = QFormLayout()

        self.label_nama = QLabel("Nama: ", self)
        self.label_kelas = QLabel("Kelas: ", self)
        self.label_npm = QLabel("NPM: ", self)
        self.label_email = QLabel("Email: ", self)
        self.label_jurusan = QLabel("Jurusan: ", self)

        self.input_nama = QLineEdit(self)
        self.input_kelas = QLineEdit(self)
        self.input_npm = QLineEdit(self)
        self.input_email = QLineEdit(self)
        self.input_jurusan = QLineEdit(self)

        self.layout.addRow(self.label_nama, self.input_nama)
        self.layout.addRow(self.label_kelas, self.input_kelas)
        self.layout.addRow(self.label_npm, self.input_npm)
        self.layout.addRow(self.label_email, self.input_email)
        self.layout.addRow(self.label_jurusan, self.input_jurusan)
        
        self.hasil_label = None

        self.button = QPushButton("Tampilkan", self)
        self.layout.addRow(self.button)

        self.button.clicked.connect(self.tampilkan_hasil)

        self.setLayout(self.layout)
        self.setWindowTitle("Contoh Program PyQt5")
        self.setGeometry(400, 300, 600, 100)
        self.show()

    def tampilkan_hasil(self):
        nama = self.input_nama.text()
        kelas = self.input_kelas.text()
        npm = self.input_npm.text()
        email = self.input_email.text()
        jurusan = self.input_jurusan.text()
        hasil = f'Nama : {nama}\nKelas : {kelas}\nNPM : {npm}\nEmail : {email}\nJurusan : {jurusan}'

        if nama == '' or kelas == '' or npm == '' or email == '':
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Critical)
            msg.setText("Data tidak boleh kosong")
            msg.setWindowTitle("Error")
            msg.exec_()
        else: 
            if self.hasil_label == None:
                self.hasil_label = QLabel(hasil, self)
                self.layout.addRow(self.hasil_label)

            else: 
                self.hasil_label.setText(hasil)

            self.input_nama.clear()
            self.input_kelas.clear()
            self.input_npm.clear()
            self.input_email.clear()
            self.input_jurusan.clear()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MainWindow()
    sys.exit(app.exec_())