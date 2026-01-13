from flask import render_template
from app.main import bp


@bp.route('/', methods=['GET'])
@bp.route('/index', methods=['GET'])
def index():
    return render_template('index.html', title='Home')

@bp.route('/chat', methods=['GET'])
def chatroom():
    return render_template('chatroom.html', title='Chatroom')
