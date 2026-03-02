"""
Есть функция rnd2, которая возвращает равновероятно 0 или 1
Необходимо реализовать функцию rnd3, которая будет равновероятно возвращать 0, 1 или 2

"""

def rnd3():
    while True:
        first = rnd2()
        second = rnd2()
        res = first * 2 + second
        if res < 3:
            return res
def rnd3():
    while True:
        first = rnd2()
        second = rnd2()
        res = first + secocnd
        if first != 1 and second != 0:
            return res
