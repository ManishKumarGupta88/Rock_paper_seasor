from flask import Flask, jsonify, render_template, request
import random

app = Flask(__name__, static_folder='.', template_folder='.')

CHOICES = ['rock', 'paper', 'scissors']

RESULTS = {
    ('rock', 'scissors'): 'win',
    ('rock', 'paper'): 'lose',
    ('paper', 'rock'): 'win',
    ('paper', 'scissors'): 'lose',
    ('scissors', 'paper'): 'win',
    ('scissors', 'rock'): 'lose',
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/play', methods=['POST'])
def play():
    data = request.get_json() or {}
    player_choice = data.get('choice')
    if player_choice not in CHOICES:
        return jsonify({'error': 'Invalid choice'}), 400

    computer_choice = random.choice(CHOICES)
    if player_choice == computer_choice:
        result = 'tie'
    else:
        result = RESULTS.get((player_choice, computer_choice), 'lose')

    return jsonify({
        'player': player_choice,
        'computer': computer_choice,
        'result': result,
    })

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
