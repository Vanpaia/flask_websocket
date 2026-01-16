import time

class GameState:
    def __init__(self, round_length = 30000):
        self.round_length = round_length
        self.end_time = 0
        self.is_paused = True
        self.is_active = False 
        self.pause_time_remaining = round_length
        self.players = set() 
        self.questions = set()
        self.current_round = 1 
        self.total_rounds = 5
        self.submissions = {}

    def start_round(self):
        self.is_paused = False
        self.is_active = True
        now = time.time() * 1000
        self.end_time = now + self.round_length
        self.pause_time_remaining = self.round_length

    def reset(self):
        self.is_paused = True
        self.is_active = False
        self.pause_time_remaining = self.round_length
        self.players = set()
        self.questions = set()
        self.current_round = 1
        self.total_rounds = 5
        self.submissions = {}

    def pause_round(self):
        self.is_paused = True
        now = time.time() * 1000
        self.pause_time_remaining = max(0, self.end_time - now)

    def unpause_round(self):
        self.is_paused = False
        now = time.time() * 1000
        self.end_time = now + self.pause_time_remaining 

    def next_round(self):
        if self.current_round < self.total_rounds:
            self.current_round += 1
            self.start_round()

    def previous_round(self):
        if self.current_round > 1:
            self.current_round -= 1
        self.start_round()

    def get_remaining_ms(self):
        if self.is_paused:
            return self.pause_time_remaining
        
        now = time.time() * 1000
        remaining = self.end_time - now
        return max(0, int(remaining))

    def emit_timer_update(self, socketio):
        remaining = self.get_remaining_ms()
        socketio.emit('timer_status_update', {
            'remaining_ms': remaining,
            'is_paused': self.is_paused,
            'is_active': self.is_active,
            'current_round': self.current_round,
        })
        return remaining


def background_timer_task(socketio, state):
    while state.is_active is True:
        socketio.sleep(0.5)
        remaining = state.emit_timer_update(socketio)
        if remaining <= 0:
            state.next_round()

