number = int(input("Введите число: "))

def is_palindrome(n):
    copy = n
    rev = 0

    while n > 0:
        last_digit = n % 10
        rev = rev * 10 + last_digit
        n = n // 10

    return copy == rev

print(number,"=", is_palindrome(number))  