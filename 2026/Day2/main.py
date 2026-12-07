#turn the letters into numbers and count the loops traveled. at the end count the extra traveled after the last finished loop.

def main():
    #part 1
    with open("input.txt", 'r', encoding='utf-8') as file:
        input = file.read()

        print(input)


        loop_count = 0
        current_pos = 1
        for char in input:
            new_pos = label_to_number(char)
            if new_pos <= current_pos:
                loop_count += 1
            current_pos = new_pos

        print(f'distance traveled: {loop_count*6+current_pos-1}')

    #part 2
    with open("input.txt", 'r', encoding='utf-8') as file:
        input = file.read()

        print(input)

        hash_map = {}
        for char in input:
            number = label_to_number(char)
            hash_map[number] = hash_map.get(number, 0) + 1

        used_set = set()
        used_set.add(1)
        dist = 6 if 1 in hash_map else 0
        pos = 1
        isOver = False

        while not isOver:
            dist += (hash_map.get(pos, 1)-1)*6
            isOver = True
            for i in range(5,0,-1):
                new_tar = (pos+i-1)%6+1
                if new_tar in hash_map and not new_tar in used_set:
                    used_set.add(new_tar)
                    dist += i
                    pos = new_tar
                    isOver = False
                    break

        print(f"max possible distance is: {dist}")
        #print(used_set)
        #print(hash_map)



def label_to_number(label):
    match label:
        case 'r':
            return 1
        case 'o':
            return 2
        case 'y':
            return 3
        case 'g':
            return 4
        case 'b':
            return 5
        case 'v':
            return 6
        case _:
            raise ValueError(f"Invalid label: {label}")


if __name__ == "__main__":
    main()