try:
    x = int(input())
    y = int(input())
    
    z = x / y
except ValueError:
    print("\nНужно ввести два целых числа !!!")
except ZeroDivisionError:
    print("\nНа ноль делить нельзя !!!")
else:
    print(x,"/",y,"=",z)