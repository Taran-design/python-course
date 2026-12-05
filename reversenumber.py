def reverse_number(number, reverse):
    if number == 0:
        return reverse
    digit = number % 10
    reverse = reverse * 10 + digit
    return reverse_number(number // 10, reverse)

number = int(input("Enter the number to reverse:"))
result = reverse_number(number, 0)
print("Original number:", number)
print("Reversed number:", result)