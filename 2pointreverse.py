numbers = [10, 20, 30, 40, 50, 60, 70, 80]
left = 0
right = len(numbers) - 1
while left < right:
    numbers[left], numbers[right] = numbers[right], numbers[left]
    left = left + 1
    right = right - 1
print("Reversed list:", numbers)