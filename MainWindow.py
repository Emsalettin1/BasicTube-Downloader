from PyQt6.QtWidgets import QMainWindow, QLineEdit, QLabel, QVBoxLayout, QWidget, QPushButton, QComboBox, QMessageBox, QProgressBar
from DownloadThread import DownloadThread

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("BasicTube Downloader")
        self.setFixedSize(200, 150)
        
        self.label = QLabel("Enter a URL:")
        self.input = QLineEdit()

        self.combobox = QComboBox()
        self.combobox.addItems(['High Quality', 'Low Quality', 'Audio Only'])

        self.button = QPushButton("Download")
        self.button.clicked.connect(self.onclick)

        self.progressbar = QProgressBar()
        self.progressbar.setValue(0)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input)
        layout.addWidget(self.combobox)
        layout.addWidget(self.button)
        layout.addWidget(self.progressbar)

        container = QWidget()
        container.setLayout(layout)

        self.setCentralWidget(container)

    def onclick(self):
        quality = self.combobox.currentText()
        if quality == "High Quality":
            video_quality = "bestvideo+bestaudio/best"
        elif quality == 'Low Quality':
            video_quality = "worst"
        else:
            video_quality = "bestaudio/best"

        url = self.input.text()

        self.button.setEnabled(False)
        self.progressbar.setVisible(True)
        self.progressbar.setValue(0)

        self.download_thread = DownloadThread(url, video_quality)
        self.download_thread.progress.connect(self.update_progress)
        self.download_thread.finished.connect(self.download_finished)
        self.download_thread.error.connect(self.download_error)
        self.download_thread.start()

    def update_progress(self, value):
        self.progressbar.setValue(value)
    
    def download_finished(self):
        self.button.setEnabled(True)
        self.progressbar.setValue(100)
        QMessageBox.information(self, "Success", "Download completed!")
    
    def download_error(self, error_msg):
        self.button.setEnabled(True)
        self.progressbar.setVisible(False)
        QMessageBox.critical(self, "Error", error_msg)