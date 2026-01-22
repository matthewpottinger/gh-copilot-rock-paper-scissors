# write a rock, paper, scissors game 
import random

def get_choice_from_input(user_input):
    """Convert user input (1-5) to a choice name. Returns None if invalid."""
    choices = ['rock', 'paper', 'scissors', 'lizard', 'spock']
    if user_input in ['1', '2', '3', '4', '5']:
        return choices[int(user_input) - 1]
    return None

def determine_winner(user_choice, computer_choice):
    """Determine the winner of a round. Returns 'user', 'computer', or 'tie'."""
    wins = {
        'rock': ['scissors', 'lizard'],
        'paper': ['rock', 'spock'],
        'scissors': ['paper', 'lizard'],
        'lizard': ['paper', 'spock'],
        'spock': ['scissors', 'rock']
    }
    
    if user_choice == computer_choice:
        return 'tie'
    elif computer_choice in wins[user_choice]:
        return 'user'
    else:
        return 'computer'

#define main function that handles all the logic
def main():
    choices = ['rock', 'paper', 'scissors', 'lizard', 'spock']
    user_score = 0
    computer_score = 0
    rounds = 5

    print("Welcome to Rock, Paper, Scissors, Lizard, Spock!")
    print(f"We will play {rounds} rounds. May the best player win!")
    print("\nChoices:")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")
    print("4 - Lizard")
    print("5 - Spock")

    for round in range(1, rounds + 1):
        print(f"\nRound {round}:")
        user_input = input("Enter your choice (1-5): ").strip()
        
        user_choice = get_choice_from_input(user_input)
        while user_choice is None:
            user_input = input("Invalid choice. Please enter a number from 1 to 5: ").strip()
            user_choice = get_choice_from_input(user_input)

        computer_choice = random.choice(choices)
        
        print(f"You chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        if result == 'tie':
            print("It's a tie!")
        elif result == 'user':
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1 

#call main function to start the game

    print("\nFinal Scores:")
    print(f"You: {user_score} | Computer: {computer_score}")
    if user_score > computer_score:        
        print("Congratulations! You are the overall winner!")
    elif computer_score > user_score:
        print("Computer is the overall winner! Better luck next time.")
    else:
        print("It's an overall tie!")       

if __name__ == "__main__":
    main()

