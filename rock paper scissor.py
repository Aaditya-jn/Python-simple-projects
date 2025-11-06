import random

print("Welcome to Rock, Paper and Scissors")
l = ["rock", "paper", "scissors"]
x = random.choice(l)


win_map = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}
# defines the rules of who beats whom in Rock-Paper-Scissors.


choice = input("Rock, Paper or Scissors? : ").lower()

if choice == "rock" or choice == "paper" or choice == "scissors":
    yours = print("You choose : ",choice)
    comps = print("Computer choose : ",x)

    if choice == x:
        print("It's a tie!")
    elif win_map[choice] == x:
        print("You win! Your", choice, "beats", x)
    
   























# yours = print("You choose : ",choice)
#    comps = print("Computer choose : ",x)

# if choice == x:
#     print("It's a tie!")
# elif win_map[choice] == x:
#     print("You win! Your", choice, "beats", x)
# else:
#     print("You lose! Computer's", x, "beats", choice) 
   














