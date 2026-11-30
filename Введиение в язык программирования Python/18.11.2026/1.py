raw_input = input("Введите числа через пробел : ").split()
nums = []
for item in raw_input:
    nums.append(int(item))
    
def find_min_index(numbers):
    min_index = 0
    for i in range(len(numbers)):
        if numbers[i] < numbers[min_index]:
            min_index = i
    return min_index

print("Индекс минимального объекта = ",find_min_index(nums))