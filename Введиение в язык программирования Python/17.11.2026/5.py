x = int(input("Введите первое число: "))
y = int(input("Введите второе число: "))

def num(a, b):
    if a > b:
        a, b = b, a
    res = 1
    for i in range(a,b + 1):
        res *= i
    return res
print("Произведение чисел в диапозоне: ",num(x, y))