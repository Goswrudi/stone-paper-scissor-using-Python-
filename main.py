print("Welcome to our game rock/paper/scissor")

options = ("rock", "paper", "scissor")

import random
computer = random.choice(options)
you = str(input("Enter a choice (rock/paper/scissor) : ")).lower()

print(f"The choice computer choose is '{computer}' : ")
print(f"The choice you choose is '{you}' : ")

while you not in options:
    you = str(input('''You're prevously entered option is invalid :(
      
Try again :)  '''))

if(computer == "rock" and you == "rock"):
    print("Aww snap!! It's a draw big boy......")

elif(computer == "rock" and you == "scissor") or \
(computer == "paper" and you == "rock") or \
(computer == "scissor" and you == "paper"):
    print("")
    print("Computer won")

elif(computer == "scissor" and you == "rock") or \
(computer == "rock" and you == "paper") or \
(computer == "scissor" and you == "paper"):
    print("")
    print("You won!! : ")

else:
    print("Something went wrong : ")


