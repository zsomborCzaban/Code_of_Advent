#part 1
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    print(input)
    sum = 0
    for indx, line in enumerate(input):
        max_value = 0
        second_max_value = 0
        for i in range(len(line)-1):
            if(int(line[i]) > max_value):
                max_value = int(line[i])
                second_max_value = int(line[i+1])
            if(int(line[i+1]) > second_max_value):
                second_max_value = int(line[i+1])
        sum += second_max_value
        sum += max_value*10
        #print(f'number for {indx}th line: {max_value}{second_max_value}')
    print(sum)

#part 2
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    sum = 0
    for line in input:
        max_values = []
        for char in line[0:12]:
            max_values.append(int(char))
        for i in range(1,len(line)-11):
            for k in range(12):
                if(int(line[i+k]) > max_values[k]):
                    max_values[k] = int(line[i+k])
                    for l in range(k+1, 12):
                        max_values[l] = int(line[i+l])

        sum += int(''.join(map(str,max_values)))
        print(f'number: {int(''.join(map(str,max_values)))}')
    print(sum)