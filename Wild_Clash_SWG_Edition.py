#Wild Clash: SWG Edition
import random

'''
Game Values:
1  → Snake
-1 → Water
0  → Gun
'''

# Mapping for user input
youDict = {
    "snake": 1,
    "water": -1,
    "gun": 0
}

# Reverse mapping to print computer's choice
reverseDict = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
}

# Computer makes a random choice
computer = random.choice([1, -1, 0])

# Ask user for input
print("Choose between:\n 1. snake\n 2. water\n 3. gun")
you = input("Enter your choice: ").lower()

# Check if input is valid
if you not in youDict:
    print("Invalid choice! Please enter snake, water, or gun.")

else:
    younum = youDict[you]

    # Show what both chose
    print(f"\nYou chose: {you.capitalize()}")
    print(f"Computer chose: {reverseDict[computer]}\n")

    # Game outcome logic
    if computer == 1 and younum == 1:
        print("Draw (Snake vs Snake)")

    elif computer == 1 and younum == -1:
        print("You lose (Snake drinks Water)")

    elif computer == 1 and younum == 0:
        print("You win (Gun kills Snake)")

    elif computer == -1 and younum == 1:
        print("You win (Snake drinks Water)")

    elif computer == -1 and younum == -1:
        print("Draw (Water vs Water)")

    elif computer == -1 and younum == 0:
        print("You lose (Water douses Gun)")

    elif computer == 0 and younum == 1:
        print("You lose (Gun kills Snake)")

    elif computer == 0 and younum == -1:
        print("You win (Water douses Gun)")

    elif computer == 0 and younum == 0:
        print("Draw (Gun vs Gun)")

    else:
        print("Something went wrong, try again.")

