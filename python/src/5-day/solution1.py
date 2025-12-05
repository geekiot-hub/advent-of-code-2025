with open("./src/5-day/input.txt") as file:
    data = file.readlines()

    # Формируем списки всех диапазонов, сохраняя мин. и макс. в этом диапазоне,
    # а также список всех имеющихся продуктов
    ranges = list()
    ingr_to_check = list()

    for row in data:
        row = row.strip()

        # Если в строчке 1 число, то это имеющихся продукт
        if row.isdigit():
            ingr_to_check.append(int(row))
            continue

        # Пропускаем пустую строчку
        if row == "":
            continue

        # В остальных случаях перед нами диапазон, добавляем его концы
        ranges.append(list(map(int, row.split("-"))))

    # Считаем кол-во имеющихся свежих продуктов
    fresh_cnt = 0

    # Перебираем все имеющиеся продукты
    for ingr in ingr_to_check:
        for min_id, max_id in ranges:
            # Если они входят в какой-то диапазон - увеличиваем счетчик
            # и выходим из цикла
            if min_id <= ingr <= max_id:
                fresh_cnt += 1
                break

    print(fresh_cnt)
