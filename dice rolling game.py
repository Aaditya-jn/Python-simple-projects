import random

print("Welcome to the Dice rolling game!")

while True:
    start = input("Roll the dice (y/n) : ").lower()

    if start == "y":
        x = random.randint(1,6)
        y = random.randint(1,6)
        print(f'({x} {y})')
    elif start == "n":
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!")
        

    