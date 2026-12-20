FUEL_PRICE_PER_LITER = 49.5
KM_PER_CONSUMPTION_UNIT = 100


def calculate_trip_cost(distance_km, fuel_consumption_per_100km, fuel_price=FUEL_PRICE_PER_LITER):
    """
    Рассчитывает необходимое количество топлива и стоимость поездки на автомобиле.

    Args:
        distance_km (float): Расстояние поездки в километрах.
        fuel_consumption_per_100km (float): Расход топлива (литров на 100 км).
        fuel_price (float): Стоимость одного литра топлива в рублях.

    Returns:
        tuple: Кортеж (объем топлива в литрах, общая стоимость поездки в рублях).
    """
    fuel_needed = distance_km * (fuel_consumption_per_100km / KM_PER_CONSUMPTION_UNIT)
    total_cost = fuel_needed * fuel_price
    return fuel_needed, total_cost


distance, consumption = map(
    float,
    input("Введите расстояние поездки (км) и расход топлива (л/100 км) через пробел: ").split()
)

liters, cost = calculate_trip_cost(distance, consumption)

print(f"Необходимый объем бензина: {liters:.2f} л")
print(f"Итоговая стоимость поездки: {cost:.2f} руб.")
