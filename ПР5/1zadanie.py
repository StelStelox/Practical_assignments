TAX_RATE = 0.13  # Налоговая ставка 13%


def calculate_tax(gross_income):
    """
    Рассчитывает сумму налога и доход после вычета налога.

    Args:
        gross_income (float): Общая сумма годового дохода до вычета налога.

    Returns:
        tuple: Кортеж из двух чисел (сумма налога, сумма «на руки»).
    """
    tax_amount = gross_income * TAX_RATE
    net_income = gross_income - tax_amount
    return tax_amount, net_income


income = float(input("Введите ваш годовой доход (руб.): "))
tax, net = calculate_tax(income)

print(f"Общая сумма дохода: {income:,.2f} руб.".replace(",", " "))
print(f"Сумма рассчитанного налога: {tax:,.2f} руб.".replace(",", " "))
print(f"Сумма «на руки» после вычета налога: {net:,.2f} руб.".replace(",", " "))
