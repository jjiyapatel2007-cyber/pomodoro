import sys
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
    self.window_title = "Pomodoro Timer"
    self.resize(300,200)
    self.remaining_seconds = 10
    self.setup_ui()
    self.timer = QTimer()
    self.timer.timeout.connect(self.update_timer)

  def format_time(self):
    minutes = self.remaining_seconds // 60
    seconds = self.remaining_seconds % 60

    return f"{minutes:02}:{seconds:02}"

    
  
  def setup_ui(self):
    self.timer_label = QLabel(self.format_time())
    
    self.timer_label.setAlignment(Qt.AlignCenter)
    self.start_button = QPushButton("Start")
    layout = QVBoxLayout()
    layout.addWidget(self.timer_label)
    layout.addWidget(self.start_button)
    self.setLayout(layout)
    self.start_button.clicked.connect(self.start_timer)
  def start_timer(self):
    self.timer.start(1000) #this will call update_timer ever 1000 millisecconds i.e. 1 second
  def update_timer(self):
    self.timer_label.setText(self.format_time())
    self.remaining_seconds -= 1
    if self.remaining_seconds < 0:
      self.timer.stop()
      self.timer_label.setText("Done!")
app = QApplication(sys.argv)
window = PomodoroWindow()
window.show()
app.exec()
