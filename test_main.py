import pytest
from unittest.mock import patch
from main import main, determine_winner, get_choice_from_input


class TestDetermineWinner:
    """Test the game logic for all possible combinations"""
    
    # Test tie scenarios
    @pytest.mark.parametrize("choice", ['rock', 'paper', 'scissors', 'lizard', 'spock'])
    def test_tie(self, choice):
        assert determine_winner(choice, choice) == 'tie'
    
    # Test rock wins
    @pytest.mark.parametrize("losing_choice", ['scissors', 'lizard'])
    def test_rock_wins(self, losing_choice):
        assert determine_winner('rock', losing_choice) == 'user'
    
    # Test rock loses
    @pytest.mark.parametrize("winning_choice", ['paper', 'spock'])
    def test_rock_loses(self, winning_choice):
        assert determine_winner('rock', winning_choice) == 'computer'
    
    # Test paper wins
    @pytest.mark.parametrize("losing_choice", ['rock', 'spock'])
    def test_paper_wins(self, losing_choice):
        assert determine_winner('paper', losing_choice) == 'user'
    
    # Test paper loses
    @pytest.mark.parametrize("winning_choice", ['scissors', 'lizard'])
    def test_paper_loses(self, winning_choice):
        assert determine_winner('paper', winning_choice) == 'computer'
    
    # Test scissors wins
    @pytest.mark.parametrize("losing_choice", ['paper', 'lizard'])
    def test_scissors_wins(self, losing_choice):
        assert determine_winner('scissors', losing_choice) == 'user'
    
    # Test scissors loses
    @pytest.mark.parametrize("winning_choice", ['rock', 'spock'])
    def test_scissors_loses(self, winning_choice):
        assert determine_winner('scissors', winning_choice) == 'computer'
    
    # Test lizard wins
    @pytest.mark.parametrize("losing_choice", ['paper', 'spock'])
    def test_lizard_wins(self, losing_choice):
        assert determine_winner('lizard', losing_choice) == 'user'
    
    # Test lizard loses
    @pytest.mark.parametrize("winning_choice", ['rock', 'scissors'])
    def test_lizard_loses(self, winning_choice):
        assert determine_winner('lizard', winning_choice) == 'computer'
    
    # Test spock wins
    @pytest.mark.parametrize("losing_choice", ['scissors', 'rock'])
    def test_spock_wins(self, losing_choice):
        assert determine_winner('spock', losing_choice) == 'user'
    
    # Test spock loses
    @pytest.mark.parametrize("winning_choice", ['paper', 'lizard'])
    def test_spock_loses(self, winning_choice):
        assert determine_winner('spock', winning_choice) == 'computer'


class TestGetChoiceFromInput:
    """Test input validation and conversion"""
    
    @pytest.mark.parametrize("input_val,expected", [
        ('1', 'rock'),
        ('2', 'paper'),
        ('3', 'scissors'),
        ('4', 'lizard'),
        ('5', 'spock'),
    ])
    def test_valid_inputs(self, input_val, expected):
        assert get_choice_from_input(input_val) == expected
    
    @pytest.mark.parametrize("invalid_input", [
        '0', '6', '10', 'a', 'rock', '', ' ', 'abc', '1.5', '-1', '!', '@'
    ])
    def test_invalid_inputs(self, invalid_input):
        assert get_choice_from_input(invalid_input) is None


class TestGameIntegration:
    """Integration tests for the full game"""
    
    @patch('builtins.input', side_effect=['1', '2', '3', '4', '5'])
    @patch('random.choice')
    def test_full_game_all_valid_inputs(self, mock_random, mock_input):
        """Test a full game with all valid inputs"""
        # Make computer always choose rock so we can predict outcomes
        mock_random.return_value = 'rock'
        
        with patch('builtins.print'):
            main()
        
        assert mock_input.call_count == 5
    
    @patch('builtins.input', side_effect=['a', '0', '6', '1', '2', '3', '4', '5'])
    @patch('random.choice')
    def test_game_with_invalid_then_valid_inputs(self, mock_random, mock_input):
        """Test that invalid inputs are rejected and user is prompted again"""
        mock_random.return_value = 'rock'
        
        with patch('builtins.print'):
            main()
        
        # Should have prompted 8 times total (3 invalid + 5 valid)
        assert mock_input.call_count == 8
    
    @patch('builtins.input', side_effect=['1', '1', '1', '1', '1'])
    @patch('random.choice')
    def test_user_wins_all_rounds(self, mock_random, mock_input):
        """Test user winning all rounds"""
        # Make computer always choose scissors (rock beats scissors)
        mock_random.return_value = 'scissors'
        
        with patch('builtins.print') as mock_print:
            main()
        
        # Check that the winning message was printed
        print_calls = [str(call) for call in mock_print.call_args_list]
        assert any('Congratulations! You are the overall winner!' in str(call) for call in print_calls)
    
    @patch('builtins.input', side_effect=['3', '3', '3', '3', '3'])
    @patch('random.choice')
    def test_computer_wins_all_rounds(self, mock_random, mock_input):
        """Test computer winning all rounds"""
        # Make computer always choose rock (rock beats scissors)
        mock_random.return_value = 'rock'
        
        with patch('builtins.print') as mock_print:
            main()
        
        # Check that computer won
        print_calls = [str(call) for call in mock_print.call_args_list]
        assert any('Computer is the overall winner!' in str(call) for call in print_calls)
    
    @patch('builtins.input', side_effect=['1', '1', '1', '1', '1'])
    @patch('random.choice')
    def test_tie_game(self, mock_random, mock_input):
        """Test a tied game"""
        # Make computer always choose rock (same as user)
        mock_random.return_value = 'rock'
        
        with patch('builtins.print') as mock_print:
            main()
        
        # Check that tie message was printed
        print_calls = [str(call) for call in mock_print.call_args_list]
        assert any("It's an overall tie!" in str(call) for call in print_calls)
