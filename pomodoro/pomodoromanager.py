from session import Session
from timer import Timer
import time
class PomodoroManager:
    def __init__(self):
        self.work_duration = 10
        self.short_break_duration = 5
        self.long_break_duration = 15
        self.total_cycles = 4
        self.current_session_index = 0
        self.sessions = self.build_sessions()

    def build_sessions(self):
        sessions = []
        for cycle in range(self.total_cycles):
            sessions.append(
                Session("Work", self.work_duration)
                )
        if cycle < self.total_cycles - 1:
            sessions.append(
            Session("Short Break", self.short_break_duration)
            )
        sessions.append(
        Session("Long Break", self.long_break_duration)
        )
        return sessions
        

    def run_session(self, session):
        print(f"Starting {session.name} session for {session.duration} seconds.")
        timer = Timer(session.duration)
        timer.resume()
    
        while timer.total_seconds > 0:
            timer.display_time()
            time.sleep(1)
            timer.tick()
        print(f"Timer complete for {session.name}")
        

    def start(self):
        while self.current_session_index < len(self.sessions):
            current_session = self.sessions[self.current_session_index]
            self.run_session(current_session)
            self.current_session_index +=1