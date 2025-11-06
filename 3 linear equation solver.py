# Three linear equation solver for integer numbers :)




a1 = int(input("Enter a1 = "))
b1 = int(input("Enter b1 = "))
c1 = int(input("Enter c1 = "))
d1 = int(input("Enter d1 = "))
a2 = int(input("Enter a2 = "))
b2 = int(input("Enter b2 = "))
c2 = int(input("Enter c2 = "))
d2 = int(input("Enter d2 = "))
a3 = int(input("Enter a3 = "))
b3 = int(input("Enter b3 = "))
c3 = int(input("Enter c3 = "))
d3 = int(input("Enter d3 = "))

det = (a1 * ((b2 * c3) - (c2 * b3))) - (b1 * ((a2 * c3) - (a3 * c2))) + (c1 * ((b3 * a2) - (a3 * b2)))
det1 = (d1 * ((b2 * c3) - (c2 * b3))) - (b1 * ((d2 * c3) - (d3 * c2))) + (c1 * ((b3 * d2) - (d3 * b2)))
det2 = (a1 * ((d2 * c3) - (c2 * d3))) - (d1 * ((a2 * c3) - (a3 * c2))) + (c1 * ((d3 * a2) - (a3 * d2))) # Corrected det2
det3 = (a1 * ((b2 * d3) - (d2 * b3))) - (b1 * ((a2 * d3) - (a3 * d2))) + (d1 * ((b3 * a2) - (a3 * b2)))

if det == 0:
    if det1 == 0 and det2 == 0 and det3 == 0:
        print("The system has infinite solutions (lines are coincident or planes intersect in a line).")
    else:
        print("The system has no solution (lines are parallel or planes are parallel/intersect in parallel lines).")
else:
    x = det1 / det
    y = det2 / det
    z = det3 / det

    if x == int(x) and y == int(y) and z == int(z):
        print("Value of x = ", int(x))
        print("Value of y = ", int(y))
        print("Value of z = ", int(z))
    else:
        print("The solution involves non-integer numbers.")
        print(f"Value of x = {x}")
        print(f"Value of y = {y}")
        print(f"Value of z = {z}")



