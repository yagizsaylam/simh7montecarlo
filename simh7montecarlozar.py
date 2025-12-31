import random

def hilelizar(n):
    a = 0
    b = 0
    c = 8  # c başlangıçta 8 olarak verilmiş
    d = 0
    e = 0
    f = 0

    for i in range(n):
        x = random.randint(1, 6)

        if x == 1:
            a += 1
        elif x == 2:
            b += 1
        elif x == 3:
            c += 1
        elif x == 4:
            d += 1
        elif x == 5:
            e += 1
        else:
            f += 1

    print("1 sayısı oranı =", a / 6)
    print("2 sayısı oranı =", b / 6)
    print("3 sayısı oranı =", c / 6)
    print("4 sayısı oranı =", d / 6)
    print("5 sayısı oranı =", e / 6)
    print("6 sayısı oranı =", f / 6)

hilelizar(3600)
