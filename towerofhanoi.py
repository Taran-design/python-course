def hanoi(n):
    if n == 1:
        return 1
    return 2 * hanoi(n - 1) + 1

discs = int(input("Enter the number of discs: "))
if discs <= 0:
    print("Enter a positive number")
else:
    result = hanoi(discs)
    print("Minimum moves required:", result)