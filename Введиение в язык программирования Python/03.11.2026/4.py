total_sum = 0
max_num = None
min_num = None
first_number = True

while True:
    num = int(input("Введите число: "))
    
    if num == 7:
        print("Good bye!")
        break
    
    total_sum += num
    
    if first_number:
        max_num = num
        min_num = num
        first_number = False
    else:
        if num > max_num:
            max_num = num
        if num < min_num:
            min_num = num

if not first_number:
    print("Сумма введенных чисел:", total_sum)
    print("Максимальное число:", max_num)
    print("Минимальное число:", min_num)
else:
    print("Не было введено ни одного числа (кроме 7).")