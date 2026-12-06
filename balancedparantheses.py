def generate(n, open_count, close_count, current, result):
    if len(current) == 2 * n:
        result.append(current)
        return
    if open_count < n:
        generate(n, open_count + 1, close_count, current + "(", result)
    if close_count < open_count:
        generate(n, open_count, close_count + 1, current + ")", result)

n = int(input("Enter the number of pairs:"))
result = []
generate(n, 0, 0, "", result)
print("Valid combinations")
for i in result:
    print(i)
print("Total valid combination:", len(result))
