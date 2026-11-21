# Даны три целых числа. Определить у какого числа больше сумма цифр. Вывод
# результата предусмотреть в основной программе. Расчет суммы цифр оформить в
# функции.

def dig_sum(num):
    tot_sum = 0
    while num > 0:
        tot_sum += num % 10
        num //= 10
    return tot_sum
a, b, c = int(input('Введите число:')), int(input('Введите число:')), int(input('Введите число:'))

SumA = dig_sum(a)
SumB = dig_sum(b)
SumC = dig_sum(c)
if SumA > SumB and SumA > SumC:
    print('Наибольшая сумма у числа:', a,'Сумма цифр:', SumA)
elif SumB > SumC and SumB > SumC:
    print('Наибольшая сумма у числа:', b, 'Сумма цифр:', SumB)
elif SumC > SumA and SumC > SumB:
    print('Наибольшая сумма у числа:', c, 'Сумма цифр:', SumC)