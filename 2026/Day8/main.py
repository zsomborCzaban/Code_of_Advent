from math import isqrt


with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    seed = input[0].split(':')[1].strip()
    password_start = int(input[1].split(':')[1].strip())
    password_length =int(input[2].split(':')[1].strip())

    print(f'seed: {seed}, passsword_start: {password_start}, password_length: {password_length}')

    generated_string = seed
    inc = 0
    #inc_sum = 0
    while len(generated_string) <= password_start + password_length:
        inc += 1
        generated_string += (generated_string[inc-1:2*inc-1])[::-1]
    print(generated_string)
    print(f'password: {generated_string[password_start-1:password_start-1+password_length:]}')



#part 2
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    seed = input[0].split(':')[1].strip()
    password_start = int(input[1].split(':')[1].strip()) + 100000000000000
    password_length =int(input[2].split(':')[1].strip())

    print(f'seed: {seed}, passsword_start: {password_start}, password_length: {password_length}')
    idx_to_idx_map = {}
    increments = []
    password = [x for x in range(password_start-1, password_start-1+password_length)]

    # inc_sum = 0
    # inc = 0
    # while inc_sum <= password_start+password_length:
    #     inc += 1
    #     inc_sum += inc
    #     increments.append((inc, inc_sum))
    #     print(f'{inc}, {inc_sum}')

    print(password)
    # print(increments)

    max_password_idx = password[-1]
    min_password_idx = password[0]
    solution_found = max_password_idx < len(seed)

    while not solution_found:
        #find last chuck
        inc = (isqrt(8 * (max_password_idx-len(seed)) + 1) + 1) // 2
        chunck_start = (inc*(inc-1)//2)
        chunck_end = (chunck_start + inc) + len(seed)
        chunck_start += len(seed)
        #print(f'start: {chunck_start}, end: {chunck_end}, seelen: {len(seed)}, start+seed: {chunck_start+len(seed)}, end+seed: {chunck_end+len(seed)}')

        #calc chunks jump index
        prev_chunck_start = chunck_end
        while not prev_chunck_start <= max(min_password_idx,len(seed)):
            chuck_start_value = inc*2 - 2
            # print(chunck_start)
            # print(chunck_end)
            print(f'chunk_start: {chunck_start}, end: {chunck_end}, inc: {inc}, passlen: {len(password)}, max_idx: {max_password_idx}, min_idx: {min_password_idx}')
            for i, number in enumerate(range(chunck_start, chunck_end)):
                # print(f'key put into map: {number}')
                idx_to_idx_map[number] = chuck_start_value - i
            inc = max(inc-1,0)
            prev_chunck_start = chunck_start
            chunck_start, chunck_end = (chunck_start - inc, chunck_start)


        print('gets out')
        #apply to pass
        solution_found = True
        max_password_idx = 0
        min_password_idx = password_start + password_length
        for i, number in enumerate(password):
            if number >= len(seed):
                password[i] = idx_to_idx_map[number]
            if password[i] > max_password_idx:
                max_password_idx = password[i]
            if password[i] < min_password_idx:
                min_password_idx = password[i]
            if password[i] > len(seed) - 1:
                solution_found = False

    print(password)
    print("".join(list(map(lambda x: seed[x], password))))

    # generated_string = seed
    # inc = 0
    # #inc_sum = 0
    # while len(generated_string) <= password_start + password_length:
    #     inc += 1
    #     generated_string += (generated_string[inc-1:2*inc-1])[::-1]
    # print(generated_string)
    # print(f'password: {generated_string[password_start-1:password_start-1+password_length:]}')

#  sum = 0
# for i in range(1,100):
#     sum += i
#     print(f'inceremnt: {i}, overall increased length:{sum}')