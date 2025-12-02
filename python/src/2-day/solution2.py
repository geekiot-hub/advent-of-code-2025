with open("./src/2-day/input.txt", "r") as file:
    durs = file.readline().split(",")

    correct_cnt = 0

    for dur in durs:
        first, last = map(int, dur.split("-"))

        for number in range(first, last + 1):
            string_number = str(number)
            string_number_len = len(string_number)

            for letters_cnt in range(1, string_number_len // 2 + 1):
                repeat = string_number_len // letters_cnt
                if (
                    string_number[:letters_cnt] * repeat
                ) == string_number and repeat >= 2:
                    correct_cnt += number
                    break

    print(correct_cnt)
