#1
import random  # подключаем модуль для случайных чисел

h = random.randint(3,4)  # случайное число строк (3 или 4)
w = random.randint(3,4)  # случайное число столбцов (3 или 4)
summ = 0  # переменная для суммы чётных чисел
lst = [-3, -5, -2, -12, 0, 15, 4, 7, 2]  # список возможных значений
# создаём матрицу h x w из случайных элементов списка lst
matrix = [[random.choice(lst) for i in range(w)] for i in range(h)]
for row in matrix:  # выводим каждую строку матрицы
    print(row)
# считаем сумму чётных элементов
for row in matrix:
    for num in row:
        if num % 2 == 0:
            summ += num

print(summ, ' = сумма четных элементов')  # выводим результат