from math import sqrt

x = float(input("x = "))

if x < -3:
    y = x + 3
elif x < -2:
    y = x + 3
elif x < -1:
    y = sqrt(1 - (x + 1.5)**2)
elif x < 0:
    y = 0
elif x < 2:
    y = -sqrt(4 - (x -1)**2)
elif x < 4:
    y = x - 4
elif x < 6:
    y = -(x-4) /2
else:
    y = -1

print(round(x, 2), round(y, 2))
