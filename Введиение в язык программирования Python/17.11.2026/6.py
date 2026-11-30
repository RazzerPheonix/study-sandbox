x = int(input("Введите число: "))

def score(a):
    return len(str(abs(a)))
print("Кол-во чисел: ", score(x))