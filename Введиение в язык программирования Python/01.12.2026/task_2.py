product = {
    "name": "Тетрадь",
    "price": 40
}

print("Название:", product["name"])
print("Начальная цена:", product["price"])

product["price"] = 55
product["count"] = 3

print("\nНазвание:", product["name"])
print("Цена изменённая:", product["price"])
print("Счётчик:", product["count"])
print(product)