from random import uniform

R = float(input("R = "))
print("   x     y   Результат")
print("------------------------------")

for i in range(10):
    x = uniform(-2*R, 2*R)
    y = uniform(-2*R, 2*R)

    hit = ((x - R)**2 + (y - R)**2 <= R**2 and y <= x) or \
          ((x + R)**2 + (y + R)**2 <= R**2 and y >= x)

    print("{:7.2f} {:7.2f} {}".format(x, y, "Попадает" if hit else "Не попадает"))
