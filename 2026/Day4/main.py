#part 1 
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    instructions = 0
    for line in input:
       
        for pattern_len in range(1,len(line)+1):
            pattern = ['']*pattern_len
            is_valid_pattern = True

            for i, char in enumerate(line):
                if char == '?':
                    continue
                
                pattern_pos = (i+1) % pattern_len
                if(pattern[pattern_pos-1] != char and pattern[pattern_pos-1] != ''):
                    #print(f'invalid pattern: {pattern} for string: {line}')
                    is_valid_pattern = False
                    break
                pattern[pattern_pos-1] = char
            
            if is_valid_pattern:
                #print(f"valid pattern found with len: {pattern_len}")
                instructions += pattern_len
                break
    print(f"instuctions for part 1: {instructions}")

#part 2
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    actual_input = ''.join(input)
    instructions = 0
    #print(f"part 2 input: {actual_input}")

    for pattern_len in range(1,len(actual_input)+1):
        pattern = ['']*pattern_len
        is_valid_pattern = True

        for i, char in enumerate(actual_input):
            if char == '?':
                continue
            
            pattern_pos = (i+1) % pattern_len
            if(pattern[pattern_pos-1] != char and pattern[pattern_pos-1] != ''):
                #print(f'invalid pattern: {pattern} for string: {actual_input}')
                is_valid_pattern = False
                break
            pattern[pattern_pos-1] = char
        
        if is_valid_pattern:
            #print(f"valid pattern found with: {pattern} for string: {actual_input}")
            instructions = pattern_len
            break
    print(f"instuctions for part 2: {instructions}")
