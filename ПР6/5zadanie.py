MIN_COORD = 1
MAX_COORD = 8

col1 = int(input())
row1 = int(input())
col2 = int(input())
row2 = int(input())

if not (
    MIN_COORD <= col1 <= MAX_COORD
    and MIN_COORD <= row1 <= MAX_COORD
    and MIN_COORD <= col2 <= MAX_COORD
    and MIN_COORD <= row2 <= MAX_COORD
):
    print("Ошибка ввода: координаты должны быть от 1 до 8")
else:
    is_same_cell = (col1 == col2 and row1 == row2)
    is_rook_move = (col1 == col2 or row1 == row2)
    is_bishop_move = (abs(col1 - col2) == abs(row1 - row2))

    if not is_same_cell and (is_rook_move or is_bishop_move):
        print("YES")
    else:
        print("NO")

