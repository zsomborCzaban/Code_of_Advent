#part 1 
with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().split(',')

    #print(input)
    sum = 0
    for range_to_check in input:
        for i in range( int(range_to_check.split('-')[0]), int(range_to_check.split('-')[1])+1):
            str_i = str(i)
            if len(str_i) % 2 != 0:
                continue
            if str_i[0:len(str_i)//2] == str_i[len(str_i)//2::]:
                #print(f'adding: {i}')
                sum += i
    #print(sum)

#part 2
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().split(',')
    print(input)
    sum = 0
    for range_to_check in input:
        bounds = range_to_check.split('-')
        for i in range(int(bounds[0]), int(bounds[1])+1):
            #print(f'iterated i: {i}')
            str_i = str(i)
            for j in range(1, len(str_i)):
                if len(str_i) % j != 0:
                    continue
                is_valid_number = True
                for k in range((len(str_i)//j)-1):
                    #print(f'current k: {k}, fpr string: {str_i}, current j: {j}, len of str: {len(str_i)}')
                    if str_i[k*j:(k+1)*j] != str_i[(k+1)*j:(k+2)*j]:
                        is_valid_number = False
                        break
                if is_valid_number:
                    #print(f'valid number: {i}')
                    sum += i
                    break
    print(sum)