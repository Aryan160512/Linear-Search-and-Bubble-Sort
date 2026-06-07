numbers = [23, 65, 76, 77, 87, 122, 223, 456, 798]
target = int(input('Enter your target value: '))

found = False
leftCounter = 0
rightCounter = len(numbers) - 1

while not found and leftCounter <= rightCounter:
    midpoint = (rightCounter + leftCounter) // 2

    if numbers[midpoint] == target:
        found = True
        print(f'Your number is located at index {midpoint}')

    if numbers[midpoint] > target:
        rightCounter = midpoint - 1
        

    else:
        leftCounter = midpoint + 1

if not found:
    print('Number not found in the list.')
    