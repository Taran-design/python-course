numbers = [0, 5, 0, 3, 8, 0, 2]
write = 0
for read in range(len(numbers)):
    if numbers[read] != 0:
        numbers[write] = numbers[read]
        write = write + 1
while write < len(numbers):
    numbers[write] = 0
    write = write + 1
print("List after moving zeroes:", numbers)