list = [56, 43, 64, 8954, 23, 2, 1, 84, 200, 3]

length = len(list)
swapped = True

while length > 0 and swapped == True:
    swapped = False

    for i in range(length - 1):
        if list[i] > list[i + 1]:
            temp = list[i]
            list[i] = list[i + 1]
            list[i + 1] = temp

            swapped = True
            
print(f'Sorted List: {list}')