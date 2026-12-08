#part 1
with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = [line.split(' ') for line in file.read().splitlines()]
    homework = []
    for i, line in enumerate(input):
        homework.append([])
        for element in line:
            if element != '':
                homework[i].append(element)

    print(homework)

    total_sum = 0
    for i in range(len(homework[0])):
        part_sum = 0 if homework[-1][i] == '+' else 1
        for j in range(len(homework)-1):
            if homework[-1][i] == '+':
                part_sum += int(homework[j][i])
            else:
                part_sum *= int(homework[j][i])
        total_sum += part_sum
    print(total_sum)


#part 2
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    print(input)

    new_approach = [[]]
    inner_list_idx = 0
    for i in range(len(input[0])):
        new_input = ''
        for j in range(len(input)):
            if input[j][i] != ' ':
                new_input += input[j][i]

        if new_input == '':
            inner_list_idx += 1
            new_approach.append([])
        else:
            new_approach[inner_list_idx].append(new_input.strip())

    print(new_approach)

    total_sum = 0
    for line in new_approach:
        operator = line[0][-1]
        line[0] = line[0][:-1]
        part_sum = 0 if operator == '+' else 1
        for number in line:
            part_sum = part_sum + int(number) if operator == '+' else part_sum*int(number)
        total_sum += part_sum

    print(total_sum)