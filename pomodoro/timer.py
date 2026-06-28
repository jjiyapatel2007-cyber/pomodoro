
class Timer:
    def __init__(self, total_seconds):
        self.original_duration = total_seconds
        self.total_seconds = total_seconds
        self.is_running = False

    def display_time(self):
        minutes = self.total_seconds // 60
        seconds = self.total_seconds % 60
        print(f"{minutes:02}:{seconds:02}")

    def tick(self):
        if self.is_running and self.total_seconds > 0:
            self.total_seconds -= 1

    def pause(self):
        self.is_running = False

    def resume(self):
        self.is_running = True

    def reset(self):
        self.total_seconds = self.original_duration