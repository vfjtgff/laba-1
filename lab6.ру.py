from math import *

def f1(a,x):
    y = (tan(x**2/2-1)**2 + (2*cos(x-pi/6))/(1/2 + sin(a)**2))
    return y

def f2(x):
    y = pow(2, log(3-cos(pi/4+2*x), 3+sin(x)) / (1+tan(2*x/pi)**2))
    return y

fi = open("lab1_pb_in.txt", "rt")
fo = open("lab1_pb_ou.txt", "wt")

line = fi.readline()
line = fi.readline()


fo.write("+==============================+\n")
fo.write("|   A   |   X   |   F1   |   F2   |\n")
fo.write("+==============================+\n")

for line in fi:
    if line =="\n":
        continue
    (b, c) = line.split()
    a = float(b)
    x = float(c)
    fo.write("|{:5.2f} |{:5.2f} |{:6.4f} |{:6.4f} |\n".format(a, x, f1(a, x), f2(x)))

fo.write("+==============================+\n")

fi.close()
fo.close()

print("Готово! резултаты записаны в lab1_pb_ou.txt")
