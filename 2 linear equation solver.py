# Two linear equation solver for integer numbers :)

a1 = int(input("Enter a1 = "))
b1 = int(input("Enter b1 = "))
c1 = int(input("Enter c1 = "))
a2 = int(input("Enter a2 = "))
b2 = int(input("Enter b2 = "))
c2 = int(input("Enter c2 = "))



det = (a1 * b2) - (b1 * a2)
det1 = (c1 * b2) - (b1 * c2)
det2 = (a1 * c2) - (a2 * c1)


if det == 0:
    if det1 == 0 and det2 == 0:
        print("The lines are coincident (infinite solutions).")
    else:
        print("The lines are parallel (no solution).")
else:
    x = det1 / det
    y = det2 / det
    print("The value of x is =", x)
    print("The value of y is =", y)

print("Thank You :)")    








