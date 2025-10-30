#3 вариант
import random #импортируем модуль рандома
import itertools #импортируем данный модуль для генерации всех возможных пар

lists=[] #создаем пустой список для хранения 20 элементов, каждый из которых - список из 4 значений

for i in range(20): #помечаем границу списка(20 элементов)
    
    list_2 = [random.randint(-10, 10) for _ in range(4)]#заполняем список рандомными значениями от -10 до 10 по 4 значения
    
    lists.append(list_2) #добавляем этот список в основной список

unique_combinations = set()#создаем множемтво для уникальных комбинаций
for list_2 in lists: #проходим по 20 спискам
    sorted_list = tuple(sorted(list_2)) #преобразуем список в кортеж, чтобы игнорировать порядок элементов
    unique_combinations.add(sorted_list) #добавляем данный кортеж в множество

print("Уникальные комбинации:") #выводим сообщение о уникальных комбинациях
for combo in unique_combinations: #вывод каждой комбинации отдельно
    print(combo) #вывод на экран

all_combinations=set() #создаем множество для всех комбинаций
for combo in unique_combinations: #проходимся по каждой отдельно
    all_combinations.update(combo) #и добавляем в множество

unique_combinations = list(itertools.combinations(unique_combinations,2))#получаем все возможные пары

num = int(input("Введите целое число: ")) #запрашиваем у пользователя целое число, которое будет порогом для суммы пар
count_pairs = 0 #счетчик пар
all_pairs=[] #создаем пустой список для пар
for pair in unique_combinations: #проходимся отдельно по каждой паре
    if sum(pair) < num: #если сумма данных пар меньше числа, то счетчик меняется
        count_pairs += 1 # Добавляем 1 на счетчике 
        all_pairs.append(pair) #добавляем в список нужные пары

print(f"\nКоличество пар, сумма которых меньше {num}: {count_pairs}") #выводим количество нужных пар