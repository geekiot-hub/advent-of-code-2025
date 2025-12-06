with open("./src/6-day/input.txt", "r") as file:
    # Чистые и сразу разделенные элементы в строках
    data = [row.strip().split() for row in file]

    # Список, куда мы будем заносить элементы в столбцах, а не строках
    mirrored_data = [[] for _ in range(len(data[0]))]

    # Проходимся по строке и засовываем элемент в его столбец
    for row in data:
        for idx, item in enumerate(row):
            mirrored_data[idx].append(item)

    result = 0

    # Объединяем все элементы кроме последнего (это операция)
    # ставя между ними знак этой самой операции, а затем считаем значение
    # И прибавляем его в итоговую переменную
    for items in mirrored_data:
        result += eval(items[-1].join(items[:-1]))

    print("Ответ:", result)
