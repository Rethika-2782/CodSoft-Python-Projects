import random
print("Welcome to Rock-Paper-Scissor")
while True:
    #user's input
    user=input("Enter your choice Rock,Paper or Scissors:").lower()
    #computer's choice
    choices=["rock","paper","scissors"]
    computer=random.choice(choices)
    print("You chose:",user)
    print("Computer chose:",computer)
    #Game logic
    if user==computer:
        print("It's a Tie!")
    elif user=="rock":
        if computer=="scissors":
            print("You win! Rock beats Scissors!")
        else:
            print("You lose! Paper beats Rock!")
    elif user=="paper":
        if computer=="rock":
            print("You win! Paper beats Rock!")
        else:
            print("You lose! Scissors beats Paper!")
    elif user=="scissors":
        if computer=="paper":
            print("You win! Scissors beats paper!")
        else:
            print("You lose! Rock beats Scissors!")
    else:
        print("Invalid choice!Please type Rock,Paper or Scissors")
    #play again
        play_again=input("Do you want to play again?(Yes/No):").lower()
        if play_again != "Yes":
            print("Thanks for playing! Goodbye!")
            break
