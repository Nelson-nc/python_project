import random

number_to_guess = random.randint(1, 100)
while True:
    try:
        guess = int(input('Guess the number between 1 and 100: '))

        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high")
        else:
            print("Congratulations! You guessed the number.")
            break
    except ValueError:
        print("Not a valid input")
    
    


# generate a random number from 1 to 100
# Loop
    # get user guess
    # if user guess is a number
        # if user guess is greater than generated number
            # print too high
        # if user guess is less than generated number
            # print too low
        # else
            # print you guessed the number
            # Terminate
    # else 
        # print not a valid number