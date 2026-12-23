import random

def MakeMatr(n, m):
    """Инициализация прямоугольной матрицы"""
    Matr = []
    for i in range(n):
        Row= []
        for j in range(m):
          Row.append(random.randint(-5, 5))
        Matr.append(Row)
    return Matr
def PrintMatr(Matr):
    """Печать матрицы"""
    nRow, nCol = len(Matr), len(Matr[0])
    for Row in range(nRow):
        for Col in range(nCol):
            print("{0:5d}".format(Matr[Row][Col]), end=" ")
        print()
    print()
def CountZeroRows(Matr):
    """Количесство строк, содержащих хотя бы один нулевой элемент"""
    nRow, nCol = len(Matr), len(Matr[0])
    cnt = 0
    for Row in range(nRow):
        flag =0
        for Col in range(nCol):
            if Matr[Row][Col] == 0:
                flag = 1
        if flag:
            cnt += 1
    return cnt
def MaxSeriesCol(Matr):
    """Номер столбца с самой длинной серией одинаковых элементов"""
    nRow, nCol = len(Matr), len(Matr[0])
    maxLen = 0
    maxCol = 0
    for Col in range(nCol):
        cur = 1
        mx = 1
        for Row  in range(1, nRow):
            if Matr[Row][Col] == Matr[Row-1][Col]:
                cur +=1
            else:
                if cur > mx:
                    mx = cur
                cur = 1
        if cur > mx:
            mx = cur
        if mx > maxLen:
            maxLen = mx
            maxCol = Col
    return maxCol +1

n = int(input("Введите количество строк N:"))
m = int(input("Введите количество столбцов M:"))

MyMatr = MakeMatr(n, m)
print("Исходная матрица:")
PrintMatr(MyMatr)

print("Количество строк с нулем:{0}".format(CountZeroRows(MyMatr)))
print("Номер столбца с самой длиной серией:{0}".format(MaxSeriesCol(MyMatr)))
