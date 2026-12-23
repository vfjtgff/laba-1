print("Введите Xbeg,Xend, Dx и Eps:")
xb = float(input("Xbeg = "))
xe = float(input("Xend = "))
dx = float(input("Dx = "))
eps = float(input("Eps = "))

print("+----------+----------+----------+")
print("|   X   |   Y   |   N   |")
print("+----------+----------+----------+")

xt = xb
while xt <= xe:
    n = 0
    an = xt - 1
    y = an
    while True:
        n += 1
        an = -an * (xt - 1) * n /(n + 1)
        y += an
        if abs(an) < eps:
            break
    print("|{:9.2f} |{:9.4f}n|{:3d}|".format(xt, y, n + 1))
    xt += dx

print("+---------+----------+----------+")
