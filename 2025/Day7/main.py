#part 1
with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    beams = {(len(input)-1)//2}
    splits = 0
    for line in input[1:]:
        for i, char in enumerate(line):
            print(f'char: {char} with index: {i} on line: {line}')
            if char == '^':
                if i in beams:
                    print('beam hit')
                    beams.discard(i)
                    splits += 1
                    if i-1 >= 0:
                        beams.add(i-1)
                    if i+1 < len(input[i]):
                        beams.add(i+1)
    print(splits)
    print(beams)


#part 2
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    beams = {(len(input)-1)//2: 1}
    for line in input[1:]:
        for i, char in enumerate(line):
            print(f'char: {char} with index: {i} on line: {line}')
            if char == '^':
                if i in beams:
                    print('beam hit')
                    if i-1 >= 0:
                        beams[i-1] = beams.get(i-1,0) + beams[i]
                    if i+1 < len(input[i]):
                        beams[i+1] = beams.get(i+1,0) + beams[i]
                    beams.pop(i)
    timelines = 0
    timelines = sum(beams.values())
    print(timelines)
    print(beams)