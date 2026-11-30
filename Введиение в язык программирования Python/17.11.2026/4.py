import random

x = random.randint(1, 1000)
y = random.randint(1, 1000)
z = random.randint(1, 1000)
a = random.randint(1, 1000)
d = random.randint(1, 1000)

def min_num(n1,n2,n3,n4,n5):
    return min(n1,n2,n3,n4,n5)
print("Случайные числа: ", x,y,z,a,d)
print("Минимальное: ", min_num(x,y,z,a,d))