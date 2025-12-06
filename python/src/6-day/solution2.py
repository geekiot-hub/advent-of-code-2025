with open("./src/6-day/input.txt", "r") as file:
    # Строки таблицы с убранном спец. символом переноса коретки
    # НЕЛЬЗЯ использовать strip, так как это может убрать сначащие для
    # центрирования пробелы.
    data = [row.replace("\n", "") for row in file]

    # Список для всех элементов соответствующих столбцов
    mirrored_data = [[] for _ in range(len(data[0].split()))]

    # Тот же самый алгоритм
    for row in data:
        row_items = row.split()

        for idx, item in enumerate(row_items):
            mirrored_data[idx].append(item)

    # Дальше числа из строк будут получаться с помощью чанков
    # Нетрудно заметить, что в таблице находятся столбцы с шириной максимального
    # числа в этом столбце (длины чанка).
    # Столбцы разделены пробелами.
    # Если длина числа в столбце меньше длины его чанка, то оно дополняется нулями
    # с той стороны, с которой головоногому угодно.

    # Находим длины чанков для столбцов
    chunk_info = [max(map(len, column)) for column in mirrored_data]

    # Список для столбцов с их чанками (числа + n-ое кол-во пробелов)
    chunked_data = [[] for _ in range(len(mirrored_data))]

    # Проходимся по строчкам
    for idx, current_row in enumerate(data):
        # Первый чанк в строке всегда для нулевого столбца
        current_column_idx = 0

        # Указатель на начало чанка
        left_pointer = 0

        # Длина строки
        row_len = len(current_row)

        # До тей пор пока указателю на начало есть куда двигаться - двигаемся
        while left_pointer < row_len:
            # Получаем размер текущего чанка
            current_chunk = chunk_info[current_column_idx]

            # Указатель на конец чанка
            right_pointer = left_pointer + current_chunk

            # Добавляем чанк в соответствующий столбец
            chunked_data[current_column_idx].append(
                current_row[left_pointer:right_pointer]
            )

            # Переходим к следующему столбцу
            current_column_idx += 1

            # Указатель на начало следующего чанка
            # + 1 потому, что столбцы разделены незначащим пробелом. Игнор
            left_pointer = right_pointer + 1

    print(*chunked_data, sep="\n")

    result = 0

    # Проходимся по столбцам с чанками
    for column_idx, column in enumerate(chunked_data):
        # Получаем длину текущего чанка
        # Максимальный индекс с конца (так как головоногие читают справа налево)
        # Который мы можем взять у числа
        current_chunk = chunk_info[column_idx]

        # Вытаскиваем и сохраняем последний элемент - операцию над числами
        operation = column.pop().strip()

        # Строчка для нашего выражения
        expression = ""

        # Формируем числа головоногих
        for idx in range(1, current_chunk + 1):
            cephalopod_number = ""

            # Проходимся по нормальным числам, берем индекс с конца
            # И если там есть цифра, то добавляем её в число
            for normal_number in column:
                digit_or_empty = normal_number[-idx]

                if digit_or_empty != " ":
                    cephalopod_number += digit_or_empty

            # Добавляем полученное число и операцию к нему
            expression += cephalopod_number
            expression += operation

        # Последний добавленный элемент - операция, строчка выглядит так
        # x*y*z*
        # Чтобы не было ошибки, надо убрать эту мат. операцию в конце
        expression = expression[:-1]
        print(expression)

        # Прибавляем полученное значения выражения к результату
        result += eval(expression)

    # Конец!
    print("Ответ:", result)
