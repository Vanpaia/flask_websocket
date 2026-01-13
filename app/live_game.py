import time

class GameState:
    def __init__(self, round_length = 30000):
        self.remaining_ms = 0
        self.round_length = round_length
        self.end_time = 0
        self.is_paused = True
        self.pause_time_remaining = round_length
        self.players = set() 
        self.questions = set()
        self.current_question = 0
        self.submissions = {}

    def start_round(self):
        self.is_paused = False
        # Set the end time to now + length of round
        self.end_time = (time.time() * 1000) + self.round_length

    def pause_round(self):
        self.is_paused = True
        now = time.time() * 1000
        self.pause_time_remaining = max(0, self.end_time - now)

    def unpause_round(self):
        self.is_paused = False
        now = time.time() * 1000
        self.end_time = now + self.pause_time_remaining

    def get_remaining_ms(self):
        if self.is_paused:
            return self.pause_time_remaining
        
        now = time.time() * 1000
        remaining = self.end_time - now
        return max(0, int(remaining))

    def emit_timer_update(self, socketio):
            remaining = self.get_remaining_ms()
            socketio.emit('timer_update', {
                'remaining_ms': remaining,
                'is_paused': self.is_paused 
            })


def background_timer_task(socketio, state):
    while True:
        socketio.sleep(0.5)
        state.emit_timer_update(socketio)
