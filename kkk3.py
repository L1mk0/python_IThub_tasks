import math
print('Калькулятор')
print('введите +, -, *, /, ^, sqrt: ')
num1 = float(int(input('введите первое число: ')))
operation = input('введите один из знаков: ')
num2 = float(int(input('введите второе число: ')))
num3 = float(int(input('введите число для корня: ')))

match operation:
    case '+':
        result = num1 + num2
        print(f'{num1} + {num2} = {result}')
    case '-':
        result = num1 - num2
        print(f'{num1} - {num2} = {result}')
    case '*':
        result = num1 * num2
        print(f'{num1} * {num2} = {result}')
    case '/':
        result = num1 / num2
        if num2 == 0:
            print("Ошибка")
        else:
            print(f'{num1} / {num2} = {result}' )
    case '^':
        result = num1 ** num2
        print(f'{num1} ^ {num2} = {result}')
    case 'sqrt':
        result = math.sqrt(num3)
        print(f'sqrt{num3} = {result}')

##############################

order_amount = float(int(input('Сумма заказа в рублях')))
delivery_zone = input('Введите зову доставки')
if delivery_zone == 'city':
    print("доставка 200 рублей")
elif delivery_zone == 'region':
    print("доставка 500 рублей")
elif delivery_zone == 'country':
    print("доставка 1200 рубле")
else:
    print("Неверная зона доставки")

if order_amount >= 5000:
    discount = 0.5
elif order_amount >= 10000:
    discount = 0.1
elif order_amount >= 20000:
    discount = 0.15
else:
    print("Скидки нет")
discount_amount = order_amount *(1 - discount)

if discount_amount >= 15000:
    delivery_cost = 0

total = discount_amount + delivery_cost
print(f'Итоговая сумма: {total}')