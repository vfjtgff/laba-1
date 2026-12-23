x = float(input("x = "))
y = float(input("y = "))
R = float(input("R = "))

if ((x - R)**2 + (y - R)**2 <= R**2
and y <= x) or ((x + R)**2 + (y + R)**2 <= R**2 and y >= x):
    print("Попадает")
else:
    print("Не попадает")
