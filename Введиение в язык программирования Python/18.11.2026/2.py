line = input("Введите числа через пробел : ")

def sort_numbers_str(text):
    parts = text.split()
    numbers = []
    for item in parts:
        numbers.append(int(item))

    numbers.sort()

    str_numbers = []
    for num in numbers:
        str_numbers.append(str(num))

    return " ".join(str_numbers)

print("Отсортированный список =  ",sort_numbers_str(line))