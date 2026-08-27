import random



choice = input("Choose between; rock, paper, scissors: " )
print(choice)


valid_options = ["rock", "paper", "scissors"]
if choice not in valid_options:
    print("Please enter a valid option!")

computer_choice = random.choice(valid_options)
if computer_choice == choice:
    print("Tie")
elif:
    computer_choice != choice:
    print("Error")
