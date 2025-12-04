with open("./src/4-day/input.txt") as file:
    data = file.readlines()

    # Преобразовываем входные данные в бинарный вид
    paper_map = [
        list(
            map(
                lambda x: 1 if x == "@" else 0,
                row,
            )
        )
        for row in data
    ]

    # Добавляем границы в виде нулей у списка с каждой из его сторон.
    # Эта обводка позволяет при дальнейшем подсчёте не заморачиваться с соседями
    # у крайних клеток (тюков).
    paper_map = [[0] + row + [0] for row in paper_map]
    paper_map = [[0] * len(paper_map[0]), *paper_map, [0] * len(paper_map[0])]

    # Размерность получившегося списка
    n, m = len(paper_map), len(paper_map[0])

    def count_current_state() -> int:
        """
        Функция для посчета кол-ва тюков за цикл, которые можно убрать
        погрузчиками.

        Returns:
            int: кол-во тюков за цикл.
        """

        # Переменная для подсчета соседей у тюков
        # Также содержит обводку, что и карта тюков `paper_map`
        # При подсчете ответа их нужно исключить, так как это не реальные клетки
        neightbors_counter = [[0] * m for _ in range(n)]

        # Проходимся по индексам только реального поля, игнорируя обводку
        # из нулей, которые мы сделали ранее.
        for i in range(1, n - 1):
            for j in range(1, m - 1):

                # Если на карте - не тюк, то скипаем подсчет соседей
                if paper_map[i][j] == 0:
                    continue

                # Подсчёт всех соседей у тюка
                neightbors_counter[i][j] += paper_map[i + 1][j]
                neightbors_counter[i][j] += paper_map[i - 1][j]
                neightbors_counter[i][j] += paper_map[i + 1][j + 1]
                neightbors_counter[i][j] += paper_map[i + 1][j - 1]
                neightbors_counter[i][j] += paper_map[i - 1][j - 1]
                neightbors_counter[i][j] += paper_map[i - 1][j + 1]
                neightbors_counter[i][j] += paper_map[i][j + 1]
                neightbors_counter[i][j] += paper_map[i][j - 1]

        # Переменная для подсчета бумаги, которые можно убрать
        removable_paper = 0

        # Проходимся по реальным полям карты кол-ва соседей тюков
        for i in range(1, n - 1):
            for j in range(1, m - 1):
                # Если перед нами не тюк, то скипаем
                if paper_map[i][j] == 0:
                    continue

                # Если кол-во соседей тюка < 4, то учитываем его
                # А также убираем (стираем с `paper_map`, заменяя на 0)
                if neightbors_counter[i][j] < 4:
                    removable_paper += 1
                    paper_map[i][j] = 0

        return removable_paper

    # Ответ на первую часть задачи
    first_state_count = count_current_state()
    print(f"Первая часть: {first_state_count}")

    # Подсчитываем для последующих циклов и добавляем в итоговый ответ
    all_state_count = first_state_count

    while True:
        current_state_count = count_current_state()

        # Если на этом цикле убрать тюки нельзя,
        # то мы дошли до максимального кол-ва циклов уборки тюков.
        if current_state_count == 0:
            break

        # Иначе: продолжаем суммировать кол-во тюков на каждом цикле
        all_state_count += current_state_count

    print(f"Вторая часть: {all_state_count}")
