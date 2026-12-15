from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

RPS_CHOICES = ['Rock', 'Paper', 'Scissors']

WINS_AGAINST = {
    'Rock': 'Scissors',
    'Paper': 'Rock',
    'Scissors': 'Paper',
}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/rps', methods=['POST'])
def play_rps():
    data = request.get_json(silent=True) or {}
    choice = data.get('choice', '')

    if choice not in RPS_CHOICES:
        return jsonify({'error': 'Invalid choice'}), 400

    cpu = random.choice(RPS_CHOICES)

    if choice == cpu:
        result = 'tie'
    elif WINS_AGAINST[choice] == cpu:
        result = 'win'
    else:
        result = 'lose'

    return jsonify({'cpu': cpu, 'result': result})


@app.route('/api/guess', methods=['POST'])
def play_guess():
    data = request.get_json(silent=True) or {}
    guess = data.get('guess')

    if guess not in [1, 2, 3]:
        return jsonify({'error': 'Guess must be 1, 2, or 3'}), 400

    cpu = random.randint(1, 3)
    result = 'win' if guess == cpu else 'lose'

    return jsonify({'cpu': cpu, 'result': result})


if __name__ == '__main__':
    app.run(debug=True)
