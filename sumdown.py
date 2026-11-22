def sum_down(n):
    if n == 0:
        return 0 
    return n + sum_down(n - 1)
input("Recursion -a function calls itself until a base case stops it. Press Enter")
print(sum_down(1))
print(sum_down(4))
n = int(input("Enter a number (try 5 or 6):"))
guess = int(input("What is sum_down(" + str(n) + ")?"))
input("Sum down adds n to sum_down(n-1) until n reaches 0.Press Enter")
print("  sum_down(" + str(n) + ") =", sum_down(n),"  your guess:", guess)