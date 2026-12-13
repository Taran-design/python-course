def secondLargest(arr):
    largest = None
    secondLar = None
    for num in arr:
        if largest is None or num > largest:
            secondLar = largest
            largest = num
        elif num != largest and (secondLar is None or num > secondLar):
            secondLar = num
    return secondLar
numbers = [10, 50, 30, 80, 40]
answer = secondLargest(numbers)
if answer is None:
    print("Second largest doesnt exist")
else:
    print("Second largest is", answer)