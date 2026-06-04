#1
a = int(input("Enter a number: "))
if a > 0:
    print("Positive")
elif a < 0:
    print("Negative")
else:
    print("Ноль")

#2
a = int(input("Enter a number: "))
if a % 2 == 0:
    print("Even") #четное
else:
    print("odd") #нечетное

#3
a = int(input("Enter a number: "))
if a >= 18:
    print("access in allowed") #Доступ разрешен
else:
    print("access denied") #Доступ запрещен

#4
a = int(input("Enter a number: "))
if a >= 10  and a <= 50:
    print("in the range") #В диапазоне
else:
    print("Not in the range") #Не в диапазоне

#5
a = int(input("Enter a number: "))
if a == 12 or a == 1 or a == 2:
    print("Winter")
elif a == 3 or a == 4 or a == 5:
    print("Spring")
elif a == 6 or a == 7 or a == 8:
    print("Summer")
elif a == 9 or a == 10 or a == 11:
    print("Autum")
else:
    print("incorrect month number") #Неверный номер месяца

#6
x = float(input("Введите x: "))
y = float(input("Введите y: "))
if x == 0 and y == 0:
    print("В начале координат")
elif x == 0 and y != 0:
    print("На оси Y")
elif y == 0 and x != 0:
    print("На оси X")
elif x > 0 and y > 0:
    print("1 четверть")
elif x < 0 and y > 0:
    print("2 четверть")
elif x < 0 and y < 0:
    print("3 четверть")
elif x > 0 and y < 0:
    print("4 четверть")