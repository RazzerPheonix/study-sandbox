import random

list1 = [random.randint(-10,10) for _ in range(15)]
list2 = [random.randint(-10,10) for _ in range(15)]
list3 = []
list4 = []
list5 = []
list6 = []
list7 = []

list3 = list1 + list2
print("\nСписок 1:", list1)
print("\nСписок 2:", list2)
print("\nОбъединённый список:", list3)

for i in list3:
    if i not in list4:
        list4.append(i)
print("\nСписок без повторений:", list4)

for j in list1:
    if j in list2:
        list5.append(j)
print("\nСписок общих элементов:", list5)

for k in list3:
    if list3.count(k) == 1:
        list6.append(k)
print("\nСписок уникальных:", list6)


list7.append(min(list1))
list7.append(max(list1))

list7.append(min(list2))
list7.append(max(list2))
print("\nСписок состоящий из минимальных и максимальных значений:", list7)