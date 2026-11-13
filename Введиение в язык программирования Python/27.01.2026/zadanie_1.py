import random

n = 15
numbers = [random.randint(-50, 50) for _ in range(n)]
print("Список:", numbers)
print()

sum_neg = 0
for x in numbers:
    if x < 0:
        sum_neg += x
print("Сумма отрицательных:", sum_neg)

sum_even = 0
for x in numbers:
    if x % 2 == 0:
        sum_even += x
print("Сумма чётных:", sum_even)

sum_odd = 0
for x in numbers:
    if x % 2 != 0:
        sum_odd += x
print("Сумма нечётных:", sum_odd)

prod_idx = 1
for i in range(0, len(numbers), 3):
    prod_idx *= numbers[i]
print("Произведение элементов с индексами, кратными 3:", prod_idx)

i_min = numbers.index(min(numbers))
i_max = numbers.index(max(numbers))
left = min(i_min, i_max)
right = max(i_min, i_max)

if right - left <= 1:
    print("Между минимальным и максимальным нет элементов")
else:
    prod_between = 1
    for i in range(left + 1, right):
        prod_between *= numbers[i]
    print("Произведение между min и max:", prod_between)

positive_indexes = []
for i in range(len(numbers)):
    if numbers[i] > 0:
        positive_indexes.append(i)

if len(positive_indexes) < 2:
    print("Положительных элементов меньше двух, считать нечего")
else:
    first = positive_indexes[0]
    last = positive_indexes[-1]
    sum_between = 0
    for i in range(first + 1, last):
        sum_between += numbers[i]
    print("Сумма между первым и последним положительными:", sum_between)