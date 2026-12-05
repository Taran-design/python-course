def is_power_of_four(n):
    if n == 1:
        return 1
    if n <= 0 or n % 4 != 0:
        return False
    return is_power_of_four(n // 4)
num = int(input("Enter a number to check power of four:"))
result = is_power_of_four(num)
if result:
    print(num, "is a power of 4")
else:
    print(num, "is not a power of 4")