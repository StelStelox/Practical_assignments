B5000 = 5000
B2000 = 2000
B1000 = 1000
B500 = 500
B200 = 200
B100 = 100


def dispense_cash(amount):
    """
    Рассчитывает количество купюр каждого номинала для выдачи суммы жадным алгоритмом.

    Args:
        amount (int): Запрашиваемая сумма (кратная 100).

    Returns:
        tuple: Количество купюр номиналами 5000, 2000, 1000, 500, 200 и 100.
    """
    count_5000 = amount // B5000
    remainder = amount % B5000

    count_2000 = remainder // B2000
    remainder %= B2000

    count_1000 = remainder // B1000
    remainder %= B1000

    count_500 = remainder // B500
    remainder %= B500

    count_200 = remainder // B200
    remainder %= B200

    count_100 = remainder // B100

    return count_5000, count_2000, count_1000, count_500, count_200, count_100


requested_amount = int(input("Введите сумму для снятия (кратную 100): "))
c5000, c2000, c1000, c500, c200, c100 = dispense_cash(requested_amount)

print(f"\nОтчет о выдаче суммы {requested_amount} руб.:")
print(f"Купюр номиналом {B5000} руб.: {c5000} шт.")
print(f"Купюр номиналом {B2000} руб.: {c2000} шт.")
print(f"Купюр номиналом {B1000} руб.: {c1000} шт.")
print(f"Купюр номиналом {B500} руб.: {c500} шт.")
print(f"Купюр номиналом {B200} руб.: {c200} шт.")
print(f"Купюр номиналом {B100} руб.: {c100} шт.")
