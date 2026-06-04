#1
a = 150
b = 250
print(a+b)

#2
a = 10
b = 5
print(a*b)

#3
a = 5
b = 4
c = 5
print((a+b+c)/ 3)

#4
a = 135
b = 60
print(f'{a//b} минут и {a%b} секунд')

#5
a = 20
b = 3
print(f'{a//b} каждому, {a%b} останется')

#6
a = 7
b = 3
print(a**2)
print(b**3)

##########################################################################################

#1
a = 1200
b = 0.15
c = 0.2
new_price = (a-(a*b))
print(new_price + (new_price*c))

# 2
a = 3665 #кол-во секунд
b = 3600 #секунды в часе
hours = a//b
c = a%b #остаток секунд
d = 60
min = c//d
sec = c%d
print(f'{hours}:{min}:{sec}')



#3
a = 65 #вес
b = 1.65 #рост
imt = round(a/(b ** 2))
print(f'ves: {a}, rost: {b}, imt: {imt}')

#4
num = 141
a = num//100
b = (num // 10) % 10
c = num % 10
sum = a+b+c
multiply = a*b*c
result = multiply - sum
print(result)


#5
a = 90.5 #курс
b = 50 #пользователь хочет купить
c = 2.5 #комиссия
print((b*a) * (1 + c/100))