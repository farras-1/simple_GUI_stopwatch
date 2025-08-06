import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QFont, QFontDatabase

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0, 0, 0, 0)
        self.label_waktu = QLabel("00:00:00.00", self)
        self.mulai_btn = QPushButton("Mulai", self)
        self.stop_btn = QPushButton("Stop", self)
        self.reset_btn = QPushButton("Reset", self)
        self.timer = QTimer(self)
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("Stopwatch")
        self.setGeometry(750, 500, 500, 100)

        vertikal = QVBoxLayout()
        horizontal = QHBoxLayout()

        self.label_waktu.setAlignment(Qt.AlignCenter)
        vertikal.addWidget(self.label_waktu)

        horizontal.addWidget(self.mulai_btn)
        horizontal.addWidget(self.stop_btn)
        horizontal.addWidget(self.reset_btn)

        vertikal.addLayout(horizontal)
        self.setLayout(vertikal)

        self.setStyleSheet("""
        QWidget {
            background-color: rgb(0, 0, 0);
        }    
        QPushButton, QLabel {
            padding: 20px;
        }
        QPushButton {
            font-size: 40px;
            background-color : rgb(191, 201, 191);
        }
        QPushButton:hover {
            background-color : rgb(233, 242, 233);
        }
        QLabel {
            font-size: 70px;
            background-color: rgb(44, 235, 7);
            border-radius: 10px;        
        }                    
        """)

        font = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
        font_family = QFontDatabase.applicationFontFamilies(font)[0]
        my_font = QFont(font_family)
        self.label_waktu.setFont(my_font)
        self.mulai_btn.setFont(my_font)
        self.stop_btn.setFont(my_font)
        self.reset_btn.setFont(my_font)


        self.mulai_btn.clicked.connect(self.mulai)
        self.stop_btn.clicked.connect(self.stop)
        self.reset_btn.clicked.connect(self.reset)
        self.timer.timeout.connect(self.update_waktu)
        
    def mulai(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.label_waktu.setText("00:00:00.00")
    
    def format_waktu(self, waktu):
        jam = waktu.hour()
        menit = waktu.minute()
        detik = waktu.second()
        milidetik = waktu.msec() // 10
        return f"{jam:02}:{menit:02}:{detik:02}.{milidetik:02}"

    def update_waktu(self):
        self.time = self.time.addMSecs(10)
        self.label_waktu.setText(self.format_waktu(self.time))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Stopwatch()
    window.show()
    sys.exit(app.exec_())
