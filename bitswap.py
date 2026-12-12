a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = a + b
b = a - b
a = a - b

print("First number:", a)
print("Second number:", b)

a = a ^ b
b = a ^ b
a = a ^ b

print("First number:", a)
print("Second number:", b)

num = int(input("Enter a number to double: "))
result = num << 1

print("Doubled number:", result)

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if (num1 ^ num2) < 0:
    print("Numbers have different signs")
else:
    print("Numbers have the same sign")

dividend = int(input("Enter dividend: "))
divisor = int(input("Enter divisor: "))

if divisor == 0:
    print("Cannot divide by zero")

else:
    negative = (dividend ^ divisor) < 0
    dividend = abs(dividend)
    divisor = abs(divisor)

    quotient = 0
    while dividend >= divisor:
        dividend -= divisor
        quotient += 1

    if negative:
        quotient = -quotient
    print("Quotient:", quotient)
    print("Remainder:", dividend)
