NORMAL_MIN_TEMP = 36.0
NORMAL_MAX_TEMP = 37.0
MIN_TEMP = 35.0
MAX_TEMP = 38.0

NORMAL_MIN_PRESSURE = 110
NORMAL_MAX_PRESSURE = 130
MIN_PRESSURE = 105
MAX_PRESSURE = 140

NORMAL_MIN_PULSE = 60
NORMAL_MAX_PULSE = 100
MIN_PULSE = 55
MAX_PULSE = 110

temp = float(input("Введите температуру: "))
pressure = int(input("Введите давление: "))
pulse = int(input("Введите пульс: "))

if temp <= 0 or pressure <= 0 or pulse <= 0:
    status = "Ошибка ввода: значения должны быть больше 0"
elif (
    NORMAL_MIN_TEMP <= temp <= NORMAL_MAX_TEMP
    and NORMAL_MIN_PRESSURE <= pressure <= NORMAL_MAX_PRESSURE
    and NORMAL_MIN_PULSE <= pulse <= NORMAL_MAX_PULSE
):
    status = "Нормальное состояние"
elif (
    temp < MIN_TEMP or temp > MAX_TEMP
    or pressure < MIN_PRESSURE or pressure > MAX_PRESSURE
    or pulse < MIN_PULSE or pulse > MAX_PULSE
):
    status = "Требуется врач"
else:
    status = "Легкое недомогание"

print(f"Результат: {status}")
