#1
import random  # модуль для генерации случайных чисел
# создаём список из 20 кортежей по 4 случайных числа от -10 до 10
lst = [tuple(random.randint(-10, 10) for i in range(4)) for i in range(20)]
# получаем уникальные комбинации (без учёта порядка в кортеже)
unique_combinations = list(set(tuple(sorted(t)) for t in lst))

print(f"первоначальный лист", lst, "\n" "Уникальные комбинации:")  # выводим исходный список и уникальные комбинации
for combo in unique_combinations:
    print(combo)

num = int(input("Введите целое число: "))  # ввод числа для сравнения сумм
# собираем все числа из всех кортежей в один список
allv = [x for t in lst for x in t]
# считаем количество пар, сумма которых меньше введённого числа
count = sum(1 for i in range(len(allv)) for j in range(i + 1, len(allv)) if allv[i] + allv[j] < num)

print(f"Количество пар с суммой меньше {num}: {count}")  # вывод результата