numbers = [10, 20, 30, 40, 50]
k = 2
n = len(numbers)
k = k % n 
rotated_list = numbers[k:] + numbers[:k]
print("Original list:", numbers)
print("Left rotated list:", rotated_list)