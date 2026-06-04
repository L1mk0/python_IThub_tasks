# 1
N = int(input("Введите натуральное число N: "))
sum = 0
for i in range(1, N + 1):
    sum += i
print(f"Сумма чисел от 1 до {N} = {sum}")


# 2
N = int(input("Введите число N: "))
current = N

while current >= 1:
    print(current, end=" ")
    current -= 1

print("Пуск!")

# 3
for i in range(1, 51):
    if i % 2 == 0:
        print(i)

# 4
while True:
    age = int(input("Введите возраст (0-120): "))
    if 0 <= age <= 120:
        break
    print("Ошибка! Возраст должен быть от 0 до 120 лет.")

print(f"Возраст принят: {age}")