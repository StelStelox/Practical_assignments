def calculate_bmi(weight_kg, height_m):
    """
    Вычисляет Индекс Массы Тела (ИМТ).

    Args:
        weight_kg (float): Вес человека в килограммах.
        height_m (float): Рост человека в метрах.

    Returns:
        float: Рассчитанное значение ИМТ.
    """
    return weight_kg / (height_m ** 2)


weight, height = map(float, input("Введите ваш вес (кг) и рост (м) через пробел: ").split())
bmi = calculate_bmi(weight, height)

print(f"Ваш Индекс Массы Тела (ИМТ): {bmi:.1f}")
