def tail_sum(n, total = 0):
    if n == 0:
        return total
    return tail_sum(n - 1, total + n)
num = int(input("Enter a number: "))
result = tail_sum(num)
print("Sum of numbers =", result)