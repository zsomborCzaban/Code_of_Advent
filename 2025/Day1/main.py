#part 1
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    zero_pointings = 0
    poiting = 50
    for line in input:
        if line[0] == 'L':
            poiting -= int(line[1:])
            if poiting < 0:
                poiting *= -1
                poiting %= 100
                poiting = 100-poiting
            poiting %= 100
            if poiting == 0:
                zero_pointings += 1
                        
        if line[0] == 'R':
            poiting += int(line[1:])
            poiting %= 100
            if poiting == 0:
                zero_pointings += 1
    print(f"zero pointings for part 1: {zero_pointings}")


#part 2
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    zero_pointings = 0
    poiting = 50
    for line in input:
        if line[0] == 'R':
            poiting += int(line[1:])
            zero_pointings += poiting // 100
            poiting %= 100
        if line[0] == 'L':
            if poiting == 0:
                zero_pointings -= 1
            poiting -= int(line[1:])
            if poiting == 0:
                zero_pointings += 1
            if poiting < 0:
                zero_pointings -= poiting // 100
                poiting *= -1
                poiting %= 100
                poiting = 100 - poiting
            if poiting == 100:
                poiting = 0
                zero_pointings += 1

    print(f"zero pointings for part 2: {zero_pointings}")