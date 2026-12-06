def climb_stair(n):
    if n == 0:
        return 1
    if n < 0:
        return 0
    one_step = climb_stair(n - 1)
    two_step = climb_stair(n - 2)
    return one_step + two_step
n = int(input("Enter the number of stairs:"))
result = climb_stair(n)
print("Total number of ways:", result)