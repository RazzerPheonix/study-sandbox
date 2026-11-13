import random

n = 15
num = [random.randint(-50, 50) for _ in range(n)]
print("Исходный список:", num)
print()

even_list = [x for x in num if x % 2 == 0]
odd_list = [x for x in num if x % 2 != 0]
neg_list = [x for x in num if x < 0]
pos_list = [x for x in num if x > 0]

print("Чётные:", even_list)
print("Нечётные:", odd_list)
print("Отрицательные:", neg_list)
print("Положительные:", pos_list)