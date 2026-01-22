import pytest
import json
from app import app, game_stats


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
    # Reset stats after each test
    game_stats['user_score'] = 0
    game_stats['computer_score'] = 0
    game_stats['ties'] = 0
    game_stats['total_games'] = 0


class TestAPIEndpoints:
    """Test API endpoints"""
    
    def test_index(self, client):
        """Test the index endpoint returns API documentation"""
        response = client.get('/')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'name' in data
        assert 'endpoints' in data
    
    def test_get_choices(self, client):
        """Test getting valid choices"""
        response = client.get('/choices')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'choices' in data
        assert len(data['choices']) == 5
        assert 'rock' in data['choices']
        assert 'spock' in data['choices']
    
    def test_get_stats_initial(self, client):
        """Test getting stats when no games played"""
        response = client.get('/stats')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['total_games'] == 0
        assert data['user_score'] == 0
        assert data['computer_score'] == 0
        assert data['ties'] == 0
    
    @pytest.mark.parametrize("choice", ['rock', 'paper', 'scissors', 'lizard', 'spock'])
    def test_play_valid_choices(self, client, choice):
        """Test playing with each valid choice"""
        response = client.post(f'/play/{choice}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['user_choice'] == choice
        assert data['computer_choice'] in ['rock', 'paper', 'scissors', 'lizard', 'spock']
        assert data['outcome'] in ['win', 'lose', 'tie']
        assert 'message' in data
        assert 'stats' in data
        assert data['stats']['total_games'] == 1
    
    @pytest.mark.parametrize("choice", ['Rock', 'PAPER', 'ScIsSoRs', 'LIZARD', 'SpOcK'])
    def test_play_case_insensitive(self, client, choice):
        """Test that choices are case-insensitive"""
        response = client.post(f'/play/{choice}')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['user_choice'] == choice.lower()
    
    @pytest.mark.parametrize("invalid_choice", ['invalid', 'rock1', '123', 'stone', ''])
    def test_play_invalid_choices(self, client, invalid_choice):
        """Test playing with invalid choices returns 400"""
        response = client.post(f'/play/{invalid_choice}')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'valid_choices' in data
    
    def test_stats_update_after_game(self, client):
        """Test that stats are updated after playing"""
        # Play a game
        client.post('/play/rock')
        
        # Check stats
        response = client.get('/stats')
        data = json.loads(response.data)
        assert data['total_games'] == 1
        # Either user won, computer won, or it was a tie
        assert data['user_score'] + data['computer_score'] + data['ties'] == 1
    
    def test_reset_stats(self, client):
        """Test resetting statistics"""
        # Play some games
        client.post('/play/rock')
        client.post('/play/paper')
        client.post('/play/scissors')
        
        # Reset
        response = client.post('/reset')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['stats']['total_games'] == 0
        assert data['stats']['user_score'] == 0
        assert data['stats']['computer_score'] == 0
        assert data['stats']['ties'] == 0
    
    def test_multiple_games_stats(self, client):
        """Test that stats accumulate over multiple games"""
        # Play 10 games
        for _ in range(10):
            client.post('/play/rock')
        
        response = client.get('/stats')
        data = json.loads(response.data)
        assert data['total_games'] == 10
        assert data['user_score'] + data['computer_score'] + data['ties'] == 10


class TestGameLogicIntegration:
    """Test game logic integration with API"""
    
    def test_outcome_matches_choices(self, client):
        """Test that outcomes correctly match the game rules"""
        # We can't predict random computer choice, but we can verify logic
        # by playing many games and checking consistency
        results = {'win': 0, 'lose': 0, 'tie': 0}
        
        for _ in range(100):
            response = client.post('/play/rock')
            data = json.loads(response.data)
            
            user_choice = data['user_choice']
            computer_choice = data['computer_choice']
            outcome = data['outcome']
            
            # Verify the outcome is consistent with choices
            if user_choice == computer_choice:
                assert outcome == 'tie'
            elif computer_choice in ['scissors', 'lizard']:  # rock beats these
                assert outcome == 'win'
            else:  # paper or spock beat rock
                assert outcome == 'lose'
            
            results[outcome] += 1
        
        # With 100 games, we should see some variety (not all ties)
        assert results['win'] + results['lose'] > 0
