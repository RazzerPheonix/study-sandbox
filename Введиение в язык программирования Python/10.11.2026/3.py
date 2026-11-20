try:
    week = ["понедельник","вторник","среда","четверг","пятница","суббота","воскресенье"]
    day = int(input("Введите номер дня"))
    
    if day < 1 or day > 7:
        raise IndexError ("Нет такого дня")
    else:
        d = day - 1
        print(week[d])
except IndexError:
    print("нет такого дня")
except ValueError:
    print("Введите номер дня !!!")
finally:
    print("Проверка завершена")