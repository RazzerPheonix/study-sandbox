start = int(input("Введите первое число диапазона: "))
end = int(input("Введите второе число диапазона: "))

if start > end:
    start, end = end, start

sum_even = count_even = 0
sum_odd = count_odd = 0
sum_mult9 = count_mult9 = 0

for num in range(start, end + 1):
    if num % 2 == 0:
        sum_even += num
        count_even += 1
    else:
        sum_odd += num
        count_odd += 1
    if num % 9 == 0:
        sum_mult9 += num
        count_mult9 += 1

avg_even = sum_even / count_even if count_even > 0 else 0
avg_odd = sum_odd / count_odd if count_odd > 0 else 0
avg_mult9 = sum_mult9 / count_mult9 if count_mult9 > 0 else 0

print("Четные числа: сумма =", sum_even, ", среднее арифм. =", avg_even)
print("Нечетные числа: сумма =", sum_odd, ", среднее арифм. =", avg_odd)
print("Кратные 9: сумма =", sum_mult9, ", среднее арифм. =", avg_mult9)