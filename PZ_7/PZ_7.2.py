# Дана строка, содержащая полное имя файла. Выделить из этой
# строки название первого каталога (без символов «\»). Если
# файл содержится в корневом каталоге, то вывести символ «\».

try:
    file = input('Введите полное имя файла:') #например C:\Folder\file.txt
    print('Исходная строка:', file)
    part = file.split('\\')
    if len(part) < 2:
        raise ValueError('Некорректный путь')
    if len(part) > 2:
        new = part[1]
    else:
        new = '\\'
    print('Новая строка:', new)
except ValueError as e:
    print('Ошибка!', e)