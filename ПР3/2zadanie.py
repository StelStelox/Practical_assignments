# # 1. Список (list) изменяемый тип
my_list = [1, 2, 3]
print("Исходный список:", my_list)
my_list[0] = 100          # изменение первого элемента
print("После изменения:", my_list)
# Вывод: список изменился, т.к. list — изменяемый (mutable) тип

# 2. Кортеж (tuple) неизменяемый тип
my_tuple = (1, 2, 3)
print("\nИсходный кортеж:", my_tuple)
try:
    my_tuple[0] = 100     # попытка изменения
except TypeError as err:
    print("Ошибка:", err)
# Вывод: TypeError tuple не поддерживает изменение элементов

# 3. Строка (str) неизменяемый тип
my_string = "cat"
print("\nИсходная строка:", my_string)
try:
    my_string[0] = 'b'    # попытка изменения первого символа
except TypeError as err:
    print("Ошибка:", err)
# Вывод: TypeError строки неизменяемы, можно только создать новую строку
# Например: my_string = 'b' + my_string[1:]
