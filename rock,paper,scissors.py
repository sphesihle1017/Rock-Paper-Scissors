import random

options = ["rock", "paper", "scissors"]

while True:
    user_input = input("Lets play a game! \n" 
    " Please choose between rock, paper, scissors or Press Q to quit: ").lower()

    if user_input == "q":
        print("Thanks for playing!")
        break
    elif user_input not in options:
        print( "Invalid input, please try again.")
        continue
    else: 
        computer_input = random.choice(options)
        print(f"Computer chose {computer_input}.")

        if user_input == computer_input:
            print("It's a tie!")
        elif user_input == "rock" and computer_input == "scissors":
            print("You loose!, The computer chose scissors.")
        elif user_input == "paper" and computer_input == "rock":
            print("You win!, The computer chose rock.")
        elif user_input == "scissors" and computer_input == "paper":
            break

print("Thanks for playing!")
print("=======================")

    

        
