# Написать программу, подсчитывающую количество цифр числа, используя для этого функцию

def CoNum(n):
    count = 0
    while n > 0:
        n = n // 10
        count += 1
    print(count)
while True:
    try:
        num = int(input("Введите число:"))
        break
    except ValueError:
        print('Ошибка! Введите цифру еще раз!')
CoNum(num)