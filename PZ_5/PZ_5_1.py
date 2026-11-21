# Вариант 11. Составить функцию, которая напечатает сорок любых символов

def print_symbol():
    while True:
        symbol = input('Введите один любой символ:')

        # Проверка, введен ли один символ
        if len(symbol) == 1:
            break
        print('Ошибка! Введите втрого один символ!')

    print('Результат:')
    print(symbol * 40)
print_symbol()