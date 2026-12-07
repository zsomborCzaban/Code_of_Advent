#part 1 - with recursion
def getPointCoords(point, point_to_instructions: dict):
    instruction = point_to_instructions.get(point)
   # print(f'for point: {point}, instruction is: {instruction}')
    if instruction[0] == '=':
        return instruction[1:]
    if instruction[0] == '+':
        base_cord = getPointCoords(instruction[3], point_to_instructions)
        new_coord = [base_cord[0] + instruction[1], base_cord[1] + instruction[2]]
        new_instruction = ['=', new_coord[0], new_coord[1]]
        point_to_instructions[point] = new_instruction
        return new_coord
    if instruction[0] == '/':
        point1 = getPointCoords(instruction[1], point_to_instructions)
        point2 = getPointCoords(instruction[2], point_to_instructions)
        new_coord = [(point1[0] + point2[0])//2, (point1[1] + point2[1]) // 2]
        new_instruction = ['=', new_coord[0], new_coord[1]]
        point_to_instructions[point] = new_instruction
        return new_coord
    raise ValueError(f'incorrect instruction statement in map: {point_to_instructions}')


with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    point_to_instructions = {}

    for line in input:
        line = line.split(' ')
        if 'at' in line[1:]:
            point_to_instructions[line[0]] = ['=', int(line[3].split(',')[0]), int(line[3].split(',')[1])]
        if 'from' in line[1:]:
            point_to_instructions[line[0]] = ['+', int(line[2].split(',')[0]), int(line[2].split(',')[1]), line[4]]
        if 'between' in line[1:]:
            point_to_instructions[line[0]] = ['/', line[3], line[5]]

    #print(point_to_instructions)
    #print(getPointCoords('X', point_to_instructions))

#part 2 - recursive
def getPointCoords_part2(point, point_to_instructions: dict, point_alias: dict, points_used: set = set()):
    all_instructions = []
    alias_set = point_alias.get(point) if point_alias.get(point) is not None else [point]
    point_key = frozenset(alias_set)
    for point_to_get_instruction in alias_set:
        #print(f'for point: {point_to_get_instruction}, we get: {point_to_instructions.get(point_to_get_instruction)}, and our alias_set is: {alias_set}')
        instruction_to_extend_with = point_to_instructions.get(point_to_get_instruction)
        instruction_to_extend_with = [] if instruction_to_extend_with is None else instruction_to_extend_with
        all_instructions.extend(instruction_to_extend_with)


    for instruction in all_instructions: #should iterate all isntructions -- point alias
        if instruction[0] == '=':
            for point_to_set in alias_set:
                point_to_instructions[point_to_set] = [instruction]
            return instruction[1:]
        
        
        if point_key in points_used:
            return None
        #print(f'new batch with: {instructions_used}')

        print(f"calculating: {instruction}")

        points_used.add(point_key)
        if instruction[0] == '=':
            points_used.remove(point_key)
            for point_to_set in alias_set:
                point_to_instructions[point_to_set] = [instruction]
            return instruction[1:]
        
        if instruction[0] == '+':
            base_cord = getPointCoords_part2(instruction[3], point_to_instructions, point_alias, points_used)
            if base_cord is None:
                points_used.remove(point_key)
                continue
            new_coord = [base_cord[0] + instruction[1], base_cord[1] + instruction[2]]
            new_instruction = ['=', new_coord[0], new_coord[1]]
            for point_to_set in alias_set:
                point_to_instructions[point_to_set] = [new_instruction]

            points_used.remove(point_key)
            return new_coord

        if instruction[0] == '/':
                point1 = getPointCoords_part2(instruction[1], point_to_instructions, point_alias, points_used)
                if point1 is None:
                    points_used.remove(point_key)
                    continue
                point2 = getPointCoords_part2(instruction[2], point_to_instructions, point_alias, points_used)
                if point2 is None:
                    points_used.remove(point_key)
                    continue
                new_coord = [(point1[0] + point2[0])//2, (point1[1] + point2[1]) // 2]
                new_instruction = ['=', new_coord[0], new_coord[1]]
                for point_to_set in alias_set:
                    point_to_instructions[point_to_set] = [new_instruction]
                points_used.remove(point_key)
                return new_coord

        if instruction[0] == '*':
            point1 = getPointCoords_part2(instruction[1], point_to_instructions, point_alias, points_used)
            if point1 is None:
                points_used.remove(point_key)
                continue
            point2 = getPointCoords_part2(instruction[2], point_to_instructions, point_alias, points_used)
            if point2 is None:
                points_used.remove(point_key)
                continue
            new_coord = [(point2[0]*2  - point1[0]), (point2[1]*2 - point1[1])]
            new_instruction = ['=', new_coord[0], new_coord[1]]
            for point_to_set in alias_set:
                point_to_instructions[point_to_set] = [new_instruction]
            points_used.remove(point_key)
            return new_coord






        instructions_used.remove(str(instruction))
    return None


def addToAlias(point_alias: dict, added_point, added_to_point):
    #print(f'adding point: {added_point} to {added_to_point}\n')
    #print(f'set of added point: {point_alias[added_point]}\nset of added to point: {point_alias[added_to_point]}')
    added_point_set = point_alias.get(added_point)
    existing_set = point_alias.setdefault(added_to_point, set([added_to_point]))
    if added_point_set is None:
        existing_set.add(added_point)
        point_alias[added_point] = existing_set
        #print(f'set of added point: {point_alias[added_point]}\nset of added to point: {point_alias[added_to_point]}')
        return
    if added_point_set is not existing_set:
        union_set: set
        set_to_add: set
        if len(added_point_set) > len(existing_set):
            union_set = added_point_set
            set_to_add = existing_set
        else:
            union_set = existing_set
            set_to_add = added_point_set

        union_set.update(set_to_add)


        for point in set_to_add:
            point_alias[point] = union_set
        #print(f'set of added point: {point_alias[added_point]}\nset of added to point: {point_alias[added_to_point]}')
        return

    




with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()
    point_to_instructions = {}
    instruction_to_point = {}
    point_alias = {}

    for line in input:
        line = line.split(' ')
        if 'at' in line[1:]:
            instruction = ['=', int(line[3].split(',')[0]), int(line[3].split(',')[1])]
            duplicate = instruction_to_point.get(str(instruction))
            if duplicate is None:
                instruction_to_point[str(instruction)] = line[0]
                point_to_instructions.setdefault(line[0], []).append(instruction)
            else:
                #print(f'we got point: {line[0]} with instruction: {instruction}, and adding it to alias because point: {duplicate} already had that instruction')
                addToAlias(point_alias, line[0], duplicate)
        if 'from' in line[1:]:
            instruction = ['+', int(line[2].split(',')[0]), int(line[2].split(',')[1]), line[4]]
            duplicate = instruction_to_point.get(str(instruction))
            if duplicate is None:
                instruction_to_point[str(instruction)] = line[0]
                point_to_instructions.setdefault(line[0], []).append(instruction)
            else:
                #print(f'we got point: {line[0]} with instruction: {instruction}, and adding it to alias because point: {duplicate} already had that instruction')
                addToAlias(point_alias, line[0], duplicate)

            instruction_backwards = ['+', int(line[2].split(',')[0])*-1, int(line[2].split(',')[1])*-1, line[0]]
            duplicate_backwards = instruction_to_point.get(str(instruction_backwards))
            if duplicate_backwards is None:
                instruction_to_point[str(instruction_backwards)] = line[4]
                point_to_instructions.setdefault(line[4], []).append(instruction_backwards)
            else:
                #print(f'we got point: {line[0]} with instruction: {instruction}, and adding it to alias because point: {duplicate} already had that instruction')
                addToAlias(point_alias, line[4], duplicate_backwards)
        if 'between' in line[1:]:
            points = [line[3], line[5]]
            points.sort()
            instruction = ['/', points[0], points[1]]
            duplicate = instruction_to_point.get(str(instruction))
            if duplicate is None:
                instruction_to_point[str(instruction)] = line[0]
                point_to_instructions.setdefault(line[0], []).append(instruction)
            else:
                addToAlias(point_alias, line[0], duplicate)

            instruction2 = ['*', line[3], line[0]]
            duplicate2 = instruction_to_point.get(str(instruction2))
            if duplicate2 is None:
                instruction_to_point[str(instruction2)] = line[5]
                point_to_instructions.setdefault(line[5], []).append(instruction2)
            else:
                addToAlias(point_alias, line[5], duplicate2)

            instruction3 = ['*', line[5], line[0]]
            duplicate3 = instruction_to_point.get(str(instruction3))
            if duplicate3 is None:
                instruction_to_point[str(instruction3)] = line[3]
                point_to_instructions.setdefault(line[3], []).append(instruction3)
            else:
                addToAlias(point_alias, line[3], duplicate3)

    #print(point_to_instructions)
    #print(instruction_to_point)
    #print(point_alias)
    print(getPointCoords_part2('X', point_to_instructions, point_alias))

