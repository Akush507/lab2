# Write a program that receives a list of tuples representing (x, y) coordinates. Determine
# whether the points form a straight 

raw = input("enter coordinates eg(1 2 3 4 5 6):   ")
coordinates = raw.split()

if len(coordinates)%2 != 0:
    print("invalid input coordinates must be in pairs")

else:
    numbers = list(map(int, coordinates))
    pairs =[(numbers[i],numbers[i+1]) for i in range(0, len(numbers), 2)]
print(pairs)

if len(pairs)<2:
    print("invalid input enter more than two coordinates")
else:
    x0, y0 = pairs[0]
    x1, y1 =pairs[1]
    straight_line = True

    for i in range(2, len(pairs)):
        xi, yi = pairs[i]
        if (y1 - y0) * (xi - x1) != (yi - y1) * (x1 - x0):
            straight_line = False
            break

if straight_line:
    print("All point lie on straight line")
else:
    print("points does not lie on straight line")