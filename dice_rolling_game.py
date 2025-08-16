import random

while True:
    choice = input('Roll the dice? (y/n): ').lower() 
    if choice == 'y': 
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)

        print(f"({die1}, {die2})")
    elif choice == 'n':
        print('Thank you for playing!')
        break
    else:
        print("invalid choice")
    

# Loop
    # Ask: roll the dice?
    # If user enters y
    #   Generate two random numbers
    #   Print them
    # If user enters n
    #   Print thank you message
    #   Terminate
    # Else
    #   Print invald choice