# I am building a Easy quiz game

user_name = input("Enter your name : ")

print(f'Welcome to the game {user_name} ')

start = input("Do you want to play this amazing game?(Yes/No) ").lower()

if start == "yes":
    print("Okay!, Let's play :) ")
    print("Be ready for the exiting questions")
else:
    quit()


score = 0
answer = input("What does CPU stands for?").lower()

if answer == "central processing unit":
    print("Congratulations! Your answer is correct")
    score += 1
else:
    print("Wrong answer!")


answer = input("What does LASER stands for?").lower()

if answer == "light amplification by stimulated emission of radiation":
    print("Congratulations! Your answer is correct")
    score += 1
else:
    print("Wrong answer!")


answer = input("What does DBMS stand for?").lower()

if answer == "database management system":
    print("Congratulations! Your answer is correct")
    score += 1
else:
    print("Wrong answer!")


answer = input("What does DBA stand for?").lower()

if answer == "database administrator":
    print("Congratulations! Your answer is correct")
    score += 1
else:
    print("Wrong answer!")


answer = input("What does VIBGYOR stands for?").lower()

if answer == "violet indigo blue green yellow orange red":
    print("Congratulations! Your answer is correct")
    score += 1
else:
    print("Wrong answer!")


answer = input("What does FAANG stands for?").lower()

if answer == "facebook amazon apple netflix google":
    print("Congratulations! Your answer is correct")
    score += 1
else:
    print("Wrong answer!")



print(f'The final score of {user_name} is {score}')    










        
