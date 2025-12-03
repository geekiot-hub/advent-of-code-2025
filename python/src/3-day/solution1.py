with open("./src/3-day/input.txt", "r") as file:
    rows = list(
        map(
            lambda x: list(map(int, list(x.strip()))),
            file.readlines(),
        )
    )

    sum_power = 0

    for row in rows:
        left = 0
        right = 1

        for idx in range(1, len(row) - 1):
            if row[left] < row[idx]:
                left = idx
                right = idx + 1
            else:
                if row[right] < row[idx]:
                    right = idx

        if row[right] < row[-1]:
            right = len(row) - 1

        current_power = int(str(row[left]) + str(row[right]))

        print(current_power)

        sum_power += current_power

    print(sum_power)
