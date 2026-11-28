def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    first = fibonacci(n - 1)
    second = fibonacci(n - 2)
    return first + second
num = int(input("Enter a number position:"))
result = fibonacci(num)
print("Fibonnaci number =", result)