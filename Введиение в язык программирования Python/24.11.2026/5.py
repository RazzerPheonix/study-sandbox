def summ(a, b):
    result = 0
    for i in range(a, b):
        result += i
    return result
a = int(input("Введите начало диапозона: "))
b = int(input("Введите конец диапозона: "))
print(summ(a, b))