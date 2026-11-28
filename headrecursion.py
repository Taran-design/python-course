def head_sum(n):
    if n == 0:
        return 0
    return n + head_sum(n - 1)
num = int(input("Enter a number: "))
result = head_sum(num)
print("Sum =", result)