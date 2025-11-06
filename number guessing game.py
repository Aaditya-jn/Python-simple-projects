import random

print("Welcome to number guessing game")
x = random.randint(1,100)

while True:

    try:
        guess = int(input("Guess a number between 1 and 100 : "))

        if guess <= 100:
            if guess > x:
                print("Too high!")
            elif guess < x:
                print("Too low!")
            else:
                print("Congratulations, you guessed the number!")  
                break   
        else:
            print("Please enter a number between 1 and 100!")       
    except ValueError:
        print("Enter a valid number!")  







    

