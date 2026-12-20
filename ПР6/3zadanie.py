MIN_COORD = 1
MAX_COORD = 8

col1 = int(input())
row1 = int(input())
col2 = int(input())
row2 = int(input())

# Проверка корректности координат (от 1 до 8)
if not (
    MIN_COORD <= col1 <= MAX_COORD
    and MIN_COORD <= row1 <= MAX_COORD
    and MIN_COORD <= col2 <= MAX_COORD
    and MIN_COORD <= row2 <= MAX_COORD
):
    print("Ошибка ввода: координаты должны быть от 1 до 8")
else:
    # Клетки одного цвета, если у них одинаковая чётность суммы столбца и строки
    if (col1 + row1) % 2 == (col2 + row2) % 2:
        print("YES")
    else:
        print("NO")

