from flask import Flask, jsonify, request
import random
from main import determine_winner

app = Flask(__name__)

# Track game statistics
game_stats = {
    'user_score': 0,
    'computer_score': 0,
    'ties': 0,
    'total_games': 0
}

VALID_CHOICES = ['rock', 'paper', 'scissors', 'lizard', 'spock']


@app.route('/play/<choice>', methods=['POST'])
def play(choice):
    """
    Play a round of Rock, Paper, Scissors, Lizard, Spock
    POST /play/rock, /play/paper, /play/scissors, /play/lizard, /play/spock
    """
    choice = choice.lower()
    
    if choice not in VALID_CHOICES:
        return jsonify({
            'error': 'Invalid choice',
            'valid_choices': VALID_CHOICES
        }), 400
    
    computer_choice = random.choice(VALID_CHOICES)
    result = determine_winner(choice, computer_choice)
    
    # Update stats
    game_stats['total_games'] += 1
    if result == 'user':
        game_stats['user_score'] += 1
        outcome = 'win'
        message = f"You win! {choice.capitalize()} beats {computer_choice}"
    elif result == 'computer':
        game_stats['computer_score'] += 1
        outcome = 'lose'
        message = f"You lose! {computer_choice.capitalize()} beats {choice}"
    else:
        game_stats['ties'] += 1
        outcome = 'tie'
        message = f"It's a tie! Both chose {choice}"
    
    return jsonify({
        'user_choice': choice,
        'computer_choice': computer_choice,
        'outcome': outcome,
        'message': message,
        'stats': game_stats.copy()
    })


@app.route('/stats', methods=['GET'])
def get_stats():
    """Get current game statistics"""
    return jsonify(game_stats)


@app.route('/reset', methods=['POST'])
def reset_stats():
    """Reset game statistics"""
    game_stats['user_score'] = 0
    game_stats['computer_score'] = 0
    game_stats['ties'] = 0
    game_stats['total_games'] = 0
    return jsonify({
        'message': 'Statistics reset',
        'stats': game_stats.copy()
    })


@app.route('/choices', methods=['GET'])
def get_choices():
    """Get list of valid choices"""
    return jsonify({
        'choices': VALID_CHOICES,
        'endpoints': [f'/play/{choice}' for choice in VALID_CHOICES]
    })


@app.route('/', methods=['GET'])
def index():
    """API documentation"""
    return jsonify({
        'name': 'Rock, Paper, Scissors, Lizard, Spock API',
        'version': '1.0',
        'endpoints': {
            'POST /play/<choice>': 'Play a round (choice: rock, paper, scissors, lizard, spock)',
            'GET /stats': 'Get game statistics',
            'POST /reset': 'Reset statistics',
            'GET /choices': 'Get valid choices'
        },
        'example': 'POST /play/rock'
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
