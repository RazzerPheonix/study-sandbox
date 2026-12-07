def lucky_num(n):
    r1 = int(n[0]) + int(n[1]) + int(n[2])
    r2 = int(n[3]) + int(n[4]) + int(n[5])
    if r1 == r2:
        return True
    else:
        return False
n = input("Введите шестизначное число: ")
print(lucky_num(n))