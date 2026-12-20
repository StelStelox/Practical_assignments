MIN_POCKET = 0
MAX_POCKET = 36

pocket = int(input())

# Проверка диапазона от 0 до 36
if not (MIN_POCKET <= pocket <= MAX_POCKET):
    print("ошибка ввода")
elif pocket == 0:
    print("зеленый")
# Диапазоны 1–10 и 19–28: нечётные — красные, чётные — чёрные
elif (1 <= pocket <= 10) or (19 <= pocket <= 28):
    if pocket % 2 != 0:
        print("красный")
    else:
        print("черный")
# Диапазоны 11–18 и 29–36: нечётные — чёрные, чётные — красные
else:
    if pocket % 2 != 0:
        print("черный")
    else:
        print("красный")

