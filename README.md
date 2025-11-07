# 🎲 Dice Roller (Python)

A simple command-line dice roller built in Python.

---

## ✨ Features
- Rolls a six-sided dice (1–6)
- Keeps rolling until the user quits
- Beginner-friendly and fun!

---

## 🧩 Code
```python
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
