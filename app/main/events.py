from flask_socketio import emit
from .. import socketio, game_instance
from app.live_game import background_timer_task


@socketio.on('my event')
def handle_my_custom_event(message):
    emit('my response', {'data': message['data']})

@socketio.on('toggle_timer_request')
def handle_timer(message):
    new_state = message.get('status')
    emit('timer_status_update', {'status': new_state}, broadcast=True)

@socketio.on('next_round')
def next_round():
    if game_instance.current_round < game_instance.total_rounds:
        game_instance.next_round()
        current_time = game_instance.get_remaining_ms()
        emit('timer_status_update', {
            'is_paused': game_instance.is_paused, 
            'is_active': game_instance.is_active, 
            'remaining_ms': current_time,
            'current_round': game_instance.current_round,
        }, broadcast=True)

@socketio.on('previous_round')
def previous_round():
    game_instance.previous_round()
    current_time = game_instance.get_remaining_ms()
    emit('timer_status_update', {
        'is_paused': game_instance.is_paused, 
        'is_active': game_instance.is_active, 
        'remaining_ms': current_time,
        'current_round': game_instance.current_round,
    }, broadcast=True)

@socketio.on('start_game')
def handle_start():
    game_instance.is_active = True
    game_instance.start_round()
    socketio.start_background_task(background_timer_task, socketio, game_instance)
    emit('timer_status_update', {
        'is_paused': game_instance.is_paused, 
        'is_active': game_instance.is_active, 
        'remaining_ms': game_instance.round_length,
        'current_round': game_instance.current_round,
    }, broadcast=True)

@socketio.on('stop_game')
def handle_stop():
    game_instance.reset()
    emit('timer_status_update', {
        'is_paused': game_instance.is_paused, 
        'is_active': game_instance.is_active, 
        'remaining_ms': game_instance.round_length,
        'current_round': game_instance.current_round,
    }, broadcast=True)

@socketio.on('toggle_pause')
def handle_toggle():
    if game_instance.is_paused:
        game_instance.unpause_round()
    else:
        game_instance.pause_round()

    current_time = game_instance.get_remaining_ms()
    emit('timer_status_update', {
        'is_paused': game_instance.is_paused, 
        'is_active': game_instance.is_active, 
        'remaining_ms': current_time,
        'current_round': game_instance.current_round,
    }, broadcast=True)

@socketio.on('my broadcast event')
def handle_broadcast_event(message):
    emit('my response', {'data': message['data']}, broadcast=True)

@socketio.on('connect')
def test_connect():
    emit('my response', {'data': 'Connected'})

@socketio.on('disconnect')
def test_disconnect():
    print('Client disconnected')
