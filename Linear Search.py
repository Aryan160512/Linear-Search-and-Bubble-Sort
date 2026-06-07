list = [47, 57, 61, 11, 62, 71, 61, 55, 60, 21]
target = int(input('Give a number you want to find: '))

for i in range(len(list)):
    if list[i] == target:
        print(f'We have found your number at index {i}')
        print(i)
        break
        