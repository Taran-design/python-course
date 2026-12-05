def ReverseString(s):
    if s == "":
        return ""
    return ReverseString(s[1:]) + s[0]
word = input("Enter a word you want to reverse:")
result = ReverseString(word)
print("Original word:", word)
print("Reversed word or string:", result)