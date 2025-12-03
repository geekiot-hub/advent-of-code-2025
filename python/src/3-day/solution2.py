"""
Работает для выбора любого кол-ва чисел, если оно < длина строки.
Установите значение `needed_digits_number = 2` для решения первой части.
И значение `needed_digits_number = 12` для решения второй части.
"""

needed_digits_number = 12

with open("./src/3-day/input.txt", "r") as file:
    rows = list(
        map(
            lambda x: list(map(int, list(x.strip()))),
            file.readlines(),
        )
    )

    # Искомая максимальная сумма всех строк
    max_total_power = 0

    for row in rows:
        # Длина строки
        row_len = len(row)

        # Максимальное число в этой строчке
        best_number = ""

        # Начальный индекс для левой границы
        left_border = 0

        for digit_number in range(1, needed_digits_number + 1):
            # Определяемся со стартовым диапазоном
            # В котором будем искать максимальное числа.
            # Левая граница нужна, чтобы мы не взяли уже выбранное число.
            # Правая граница нужна, чтобы мы выбрали все числа,
            # иначе мы можем выбрать последнее число и тогда выбор последующих
            # будет невозможен, так как они должны идти за предыдущим.
            right_border = row_len - (needed_digits_number - digit_number)

            # Находим максимальную цифру в заданном диапозоне
            max_digit = max(row[left_border:right_border])
            max_digit_index = (
                row[left_border:right_border].index(max_digit) + left_border
            )

            # Обновляем правый диапозон
            left_border = max_digit_index + 1

            # И наше максимальное число
            best_number += str(max_digit)

        # Суммируем полученное число с искомым значением
        # максимальной мощности всех строк.
        max_total_power += int(best_number)

    print(max_total_power)
