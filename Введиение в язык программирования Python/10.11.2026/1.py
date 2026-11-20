try:
    x = int(input("Введите целое число: "))    
    x = x ** 2
    print(x)
except ValueError:
    print("\nВведите целое число !!!")