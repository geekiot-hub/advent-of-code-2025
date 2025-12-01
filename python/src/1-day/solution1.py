total_zero_cnt = 0
current_step = 50

with open("./src/1-day/input.txt", "r") as file:
    for step in file:
        current_step += int(step[1:]) if (step[0] == "R") else -int(step[1:])
        current_step %= 100
        total_zero_cnt += int(current_step == 0)

print(total_zero_cnt)
