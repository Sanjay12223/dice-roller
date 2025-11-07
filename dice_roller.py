import random

print("🎲 Dice Roller 🎲")

while True:
    roll = input("Roll the dice? (y/n): ").lower()
    if roll == 'y':
        print("You rolled:", random.randint(1, 6))
    elif roll == 'n':
        print("Thanks for playing!")
        break
    else:
        print("Please enter y or n")
