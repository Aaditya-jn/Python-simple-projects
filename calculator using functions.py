print("Welcome to the smart Calculator")

def Calculator():
    
    choice = input("Enter your choice (+, -, *, /) : ")

    a = int(input("Enter the first number = "))
    b = int(input("Enter the second number = "))

    if choice == "+":
        print("You chose Addition")
        print("The desired addition is = ", a + b)

    elif choice == "-":
        print("You chose Subtraction")
        print("The desired subtraction is = ", a - b)

    elif choice == "*":
        print("You chose Multiplication")
        print("The desired multiplication is = ", a * b)

    elif choice == "/":
        print("You chose Divsion")
        print("The desired division is = ", a / b)

    else:
        print("Enter valid choice!")

Calculator() 



