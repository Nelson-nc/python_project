import random

ROCK = 'r'
PAPER = 'p'
SCISSORS = 's'

emojis = {ROCK: '💎', SCISSORS: '✂', PAPER: '📃'}
choices = tuple(emojis.keys())

def get_user_choice():
    while True:
        player_choice = input('Rock, paper, or scissors? (r/p/s): ').lower()
        if player_choice in choices:
            return player_choice
        else:
            print("Invalid Choice!")
            continue

def display_choice(player_choice, computer_choice):
    print(f'You chose {emojis[player_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')

def determin_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        print("Tie")
    elif (
        (player_choice == ROCK and computer_choice == SCISSORS) or
        (player_choice == SCISSORS and computer_choice == PAPER) or
        (player_choice == PAPER and computer_choice == ROCK)):
        print("You win")
    else:
        print("You lose")
        print("Computer wins")

def play_game():
    while True:
        player_choice = get_user_choice()
        computer_choice = random.choice(choices)

        display_choice(player_choice, computer_choice)
        determin_winner(player_choice, computer_choice)


        should_continue = input('Continue? (y/n): ').lower()
        if should_continue == 'n':
            break


if __name__ == '__main__':
    play_game()





# Loop
    # Ask user to input choice r/p/s
    # If choice is not valid
    #   Print an error
    # Let the computer to make a choice
    # Print choice using (emojis)
    # Determine the winner
    # Ask the user if they want to continue
    # If not
    #   Terminate