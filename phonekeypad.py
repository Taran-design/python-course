keypad = {"2": "ABC", "3": "DEF", "4": "GHI", "5": "JKL", "6": "MNO", "7": "PQRS", "8": "TUV", "9": "WXYZ"}
def phone_combination(digits, index, current, result):
    if index == len(digits):
        result.append(current)
        return
    digit = digits[index]
    letters = keypad[digit]
    for letter in letters:
        new_current = current + letter
        phone_combination(digits, index + 1, new_current, result)
digits = input("Enter the phone digits (2-9):")
result = []
if not digits or any(digit not in keypad for digit in digits):
    print("Please enter digits between 2 and 9")
else:
    phone_combination(digits, 0, "", result)
    print("Possible combinations")
    for i in result:
        print(i)
    print("Total combinations:", len(result))