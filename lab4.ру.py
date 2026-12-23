from random import uniform

n = int(input("Элементов в массиве(N<=30) N: "))
if n > 30: n = 30
elif n < 5: n = 5

C = float(input("Число C: "))

print("Начальное состояние")
mas = []
for i in range(n):
    mas.append(uniform(-10, 10))
    print("{0:7.3f}".format(mas[i]), end=" ")
print()

cnt = 0
for i in range(n):
        if mas[i] < C:
            cnt += 1
            
last = -1
for i in range(n):
    if mas[i] < 0:
        last = i

s = 0.0
if last != -1:
    for i in range(last + 1, n):
        s += int(mas[i])

mx =mas[0]
for i in range (1, n):
    if mas[i] >mx:
        mx = mas[i]

j = 0
for i in range(n):
    if abs(mas[i] - mx) <= abs(mx) * 0.2:
        mas[j], mas[i] = mas[i], mas[j]
        j += 1

print("Конечное состояние")
for i in range(n):
    print("{0:7.3f}".format(mas[i]), end=" ")
    print()
print("Меньше С: {0}".format(cnt))
print("Сумма целых: {0:7.3F}".format(s))
