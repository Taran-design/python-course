numbers = [1, 1, 0, 0, 0, 0, 1, 0, 1]
current_streak = 0
max_streak = 0
for num in numbers:
    if num == 0:
        current_streak = current_streak + 1
        if current_streak > max_streak:
            max_streak = current_streak
    else:
        current_streak = 0
print("Maximum consecutive zeroes:", max_streak)