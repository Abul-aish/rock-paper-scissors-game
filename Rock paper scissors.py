# Rock paper scissors
import random
print("Let's play rock paper scissors")
while True:
    options=["rock","paper","scissors"]
    computer=random.choice(options)
    
    user=input("Enter your choice:")
    if user==computer:
        print("Draw!")
    elif user=="rock" and computer=="scissors":
        print("You won!")
    elif user=="paper" and computer=="rock":
        print("You won!")
    elif user=="scissors" and computer=="paper":
        print("You won!")
    elif user=="rock" and computer=="paper":
        print("You lose!")
    elif user=="paper" and computer=="scissors":
        print("You lose!")
    elif user=="scissors" and computer=="rock":
        print("You lose!")
    else:
        print("Invalid choice!")
    again=input("Do you want to play again? (yes/no):")
    if again.lower()=="no":
        break
        