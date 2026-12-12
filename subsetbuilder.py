items = input("Enter items separated by commas: ").split(",")
n = len(items)

print("Original List:", items)

print("All Subsets:")
for mask in range(2 ** n):
    subset = []
    for i in range(n):
        if mask & (1 << i):
            subset.append(items[i])
    print(subset)

print("Bit Probe:")
number = int(input("Enter a number: "))
position = int(input("Enter bit position to check: "))

if number & (1 << position):
    print("Bit is ON")
else:
    print("Bit is OFF")

print("Bit Difference:")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

difference = num1 ^ num2

print("First number:", bin(num1))
print("Second number:", bin(num2))
print("Different bits:", bin(difference))
print("Number of different bits:", difference.bit_count())

print("Summary:")
print("Number of items:", n)
print("Total number of subsets:", 2 ** n)
print("Program completed!")