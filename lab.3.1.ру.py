from math import sqrt

xb = float(input("Xbeg = "))
xe = float(input("Xend = "))
dx = float(input("Dx = "))

print("+----------+----------+")
print("|    x     |    y     |")
print("+----------+----------+")

xt = xb
while xt <= xe:
    if xt < -3:
        y = 1
    elif xt < -2:
        y = xt + 3
    elif xt < -1:
        y = sqrt(0.25 - (xt + 1.5)**2)
    elif xt < 0:
        y = 0
    elif xt < 2:
        y = -2 - sqrt(1- (xt -1)**2)
    elif xt < 4:
        y = 0
    elif xt < 6:
        y = -(xt -4) / 2
    else:
        y = -1
    print("|{:9.2f} |{:9.2f}|".format(xt, y))
    xt += dx
print("+----------+----------+")
