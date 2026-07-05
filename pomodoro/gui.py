import sys
from timer import Timer
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout
)
from PySide6.QtCore import Qt, QTimer
class PomodoroWindow(QWidget):
  def __init__(self):
    super().__init__()
    self.setWindowTitle("Pomodoro Timer")
    self.resize(300,200)
    self.timer= Timer(10)
    self.setup_ui()
    self.qt_timer = QTimer()
    self.qt_timer.timeout.connect(self.update_timer)
  def format_time(self):
    minutes = self.timer.total_seconds // 60
    seconds = self.timer.total_seconds % 60
    return f"{minutes:02}:{seconds:02}"
    
  
  def setup_ui(self):
    self.timer_label = QLabel(self.format_time())
    self.timer_label.setAlignment(Qt.AlignCenter)
    self.start_button = QPushButton("Start")
    self.pause_button = QPushButton("Pause")
    self.reset_button = QPushButton("Reset")
    layout = QVBoxLayout()
    layout.addWidget(self.timer_label)
    layout.addWidget(self.start_button)
    layout.addWidget(self.pause_button)
    layout.addWidget(self.reset_button)
    self.setLayout(layout)
    self.start_button.clicked.connect(self.start_timer)
    self.pause_button.clicked.connect(self.pause_timer)
    self.reset_button.clicked.connect(self.reset_timer)

  def start_timer(self):
    self.qt_timer.start(1000) #this will call update_timer ever 1000 millisecconds i.e. 1 second

  def pause_timer(self):
    self.timer.pause()
    self.qt_timer.stop()

  def reset_timer(self):
    self.timer.reset()
    self.timer_label.setText(self.format_time())

  def update_timer(self):
    
    self.timer.resume()
    self.timer.tick()
    self.timer_label.setText(self.format_time())
    if self.timer.total_seconds == 0:
      self.qt_timer.stop()
      self.timer_label.setText("Done!")
      print("Done")
app = QApplication(sys.argv)
window = PomodoroWindow()
window.show()
app.exec()