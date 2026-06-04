def calculator(operator,x,y):
    a = float(input("Введите первое число:"))
    b = float(input("Введите второе число:"))

    add = lambda x,y: x+y
    subtract = lambda x,y: x-y
    multiply = lambda x,y: x*y
    divide = lambda x,y: x/y if y != 0 else None

    match operator:
        case '+':
            return add(a,b)
        case '-':
            return subtract(a,b)
        case '*':
            return multiply(a,b)
        case '/':
            return divide(a,b)
            if res is None:
                return 'error div zero'
            return res
        case _:
            return 'not found operation'
print((calculator(('+'), 10, 3)))