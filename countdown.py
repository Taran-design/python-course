def countdown(n):
    if n <= 0:
        print("Countdown finished!")
        return
    print(n)
    countdown(n - 1)

def countup(n):
    if n <= 0:
        return
    countup(n - 1)
    print(n)

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def recursion_demo(n):
    if n <= 0:
        print("Base case reached")
        return
    print("Calling:", n)
    recursion_demo(n - 1)
    print("Returning:", n)

number = int(input("Enter starting number: "))
countdown(number)
countup(number)

recursion_demo(number)
num = int(input("Enter a number for factorial: "))

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(num))