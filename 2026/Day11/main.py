from collections import deque

#part 1 
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    print(input)

    acc = 2026

    for line in input:
        row = line.split(" ")
        if len(row) > 5:
            left = int(row[6]) if row[6] != 'acc' else acc
            right = int(row[8]) if row[8] != 'acc' else acc
            if row[7] == '>' and left <= right:
                continue
            if row[7] == '<' and right <= left:
                continue

        left = int(row[2]) if row[2] != 'acc' else acc
        right = int(row[4]) if row[4] != 'acc' else acc

        if row[3] == '+':
            acc = left + right
        if row[3] == '-':
            acc = left - right

    print(acc)
 

#part 2 bfs approach
# with open('input.txt', 'r', encoding='utf-8') as file:
#     input = file.read().splitlines()[::-1]

#     targets = {2026}

#     iter = -1
#     for line in input:
#         new_targets = set()
#         iter += 1
#         print(iter)

#         spitted_line = line.split(' ')
#         is_condition = len(spitted_line) > 5
#         operant = spitted_line[3]
#         left = int(spitted_line[2]) if spitted_line[2] != 'acc' else 'acc' 
#         right = int(spitted_line[4]) if spitted_line[4] != 'acc' else 'acc'

#         for target in targets:

#             calculated_target = 0

#             if operant == '-' and right == 'acc':
#                 calculated_target = left-target
#             if operant == '-' and left == 'acc':
#                 calculated_target = target + right
#             if operant == '+':
#                 if left == 'acc':
#                     calculated_target = target-right
#                 if right == 'acc':
#                     calculated_target = target-left

#             if not is_condition:
#                 new_targets.add(calculated_target)

#             if is_condition:
#                 condition_left = int(spitted_line[6]) if spitted_line[6] != 'acc' else 'acc' 
#                 condition_right = int(spitted_line[8]) if spitted_line[8] != 'acc' else 'acc'
#                 condition_operand = spitted_line[7]

#                 #if condition is not true for our current target, than we can append it. or if condition is true for our calcualted target we can append it
#                 if condition_operand == '>':
#                     if condition_left == 'acc':
#                         if target <= condition_right:
#                             new_targets.add(target)
#                         if calculated_target > condition_right:
#                             new_targets.add(calculated_target)
#                     if condition_right == 'acc':
#                         if target >= condition_left:
#                             new_targets.add(target)
#                         if calculated_target < condition_left:
#                             new_targets.add(calculated_target)


#                 if condition_operand == '<':
#                     if condition_left == 'acc':
#                         if target >= condition_right:
#                             new_targets.add(target)
#                         if calculated_target < condition_right:
#                             new_targets.add(calculated_target)
#                     if condition_right == 'acc':
#                         if target <= condition_left:
#                             new_targets.add(target)
#                         if calculated_target > condition_left:
#                             new_targets.add(calculated_target)

#         targets = new_targets

#     print(targets)
#     print(len(targets))


        
#part 2  dfs approach
# with open('input.txt', 'r', encoding='utf-8') as file:
#     input = file.read().splitlines()[::-1]

#     targets = {2026}
#     solutions = set()
#     max_iter = len(input) -1

#     job_queue = deque()

#     job_queue.append((2026, max_iter))

#     while job_queue:
#         target, iteration = job_queue.pop()
#         print(iteration)

#         spitted_line = input[iteration].split(' ')
#         is_condition = len(spitted_line) > 5
#         operant = spitted_line[3]
#         left = int(spitted_line[2]) if spitted_line[2] != 'acc' else 'acc' 
#         right = int(spitted_line[4]) if spitted_line[4] != 'acc' else 'acc'

       
#         calculated_target = 0

#         if operant == '-' and right == 'acc':
#             calculated_target = left-target
#         if operant == '-' and left == 'acc':
#             calculated_target = target + right
#         if operant == '+':
#             if left == 'acc':
#                 calculated_target = target-right
#             if right == 'acc':
#                 calculated_target = target-left

#         if not is_condition:
#             job_queue.append((calculated_target, iteration-1))
#             solutions.add(calculated_target) if iteration == 0 else job_queue.append((calculated_target, iteration-1)) 

#         if is_condition:
#             condition_left = int(spitted_line[6]) if spitted_line[6] != 'acc' else 'acc' 
#             condition_right = int(spitted_line[8]) if spitted_line[8] != 'acc' else 'acc'
#             condition_operand = spitted_line[7]

#             #if condition is not true for our current target, than we can append it. or if condition is true for our calcualted target we can append it
#             if condition_operand == '>':
#                 if condition_left == 'acc':
#                     if target <= condition_right:
#                         job_queue.append((target, iteration-1))
#                         solutions.add(target) if iteration == 0 else job_queue.append((target, iteration-1))
#                     if calculated_target > condition_right:
#                         job_queue.append((calculated_target, iteration-1))
#                         solutions.add(calculated_target) if iteration == 0 else job_queue.append((calculated_target, iteration-1))
#                 if condition_right == 'acc':
#                     if target >= condition_left:
#                         job_queue.append((target, iteration-1))
#                         solutions.add(target) if iteration == 0 else job_queue.append((target, iteration-1))
#                     if calculated_target < condition_left:
#                         job_queue.append((calculated_target, iteration-1))
#                         solutions.add(calculated_target) if iteration == 0 else job_queue.append((calculated_target, iteration-1))


#             if condition_operand == '<':
#                 if condition_left == 'acc':
#                     if target >= condition_right:
#                         job_queue.append((target, iteration-1))
#                         solutions.add(target) if iteration == 0 else job_queue.append((target, iteration-1))
#                     if calculated_target < condition_right:
#                         job_queue.append((calculated_target, iteration-1))
#                         solutions.add(calculated_target) if iteration == 0 else job_queue.append((calculated_target, iteration-1))                
#                 if condition_right == 'acc':
#                     if target <= condition_left:
#                         job_queue.append((target, iteration-1))
#                         solutions.add(target) if iteration == 0 else job_queue.append((target, iteration-1))
#                     if calculated_target > condition_left:
#                         job_queue.append((calculated_target, iteration-1))
#                         solutions.add(calculated_target) if iteration == 0 else job_queue.append((calculated_target, iteration-1))


#     print(len(targets))



#part 2 bfs, with ranges approach        
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()[::-1]

    ranges = [[2026,2026]]

    iter = -1
    for line in input:
        new_ranges = []
        iter += 1
        print(iter)

        spitted_line = line.split(' ')
        is_condition = len(spitted_line) > 5
        operant = spitted_line[3]
        left = int(spitted_line[2]) if spitted_line[2] != 'acc' else 'acc' 
        right = int(spitted_line[4]) if spitted_line[4] != 'acc' else 'acc'

        for range in ranges:

            calculated_range_left = 0

            if operant == '-' and right == 'acc':
                calculated_range_left = left-range[1]
            if operant == '-' and left == 'acc':
                calculated_range_left = range[0] + right
            if operant == '+':
                if left == 'acc':
                    calculated_range_left = range[0]-right
                if right == 'acc':
                    calculated_range_left = range[0]-left

            calculated_range = [calculated_range_left, calculated_range_left + range[1] - range[0]]

            if not is_condition:
                new_ranges.append(calculated_range)

            if is_condition:
                condition_left = int(spitted_line[6]) if spitted_line[6] != 'acc' else 'acc' 
                condition_right = int(spitted_line[8]) if spitted_line[8] != 'acc' else 'acc'
                condition_operand = spitted_line[7]

                #if condition is not true for our current target, than we can append it. or if condition is true for our calcualted target we can append it
                if condition_operand == '<':
                    tmp = condition_left
                    condition_left = condition_right
                    condition_right = tmp

                # acc > right
                if condition_left == 'acc':
                    if range[1] <= condition_right:
                        new_ranges.append(range)
                    if range[0] <= condition_right < range[1]:
                        new_ranges.append([range[0],condition_right])
                    if calculated_range[0] > condition_right:
                        new_ranges.append(calculated_range)
                    if calculated_range[0] <= condition_right < calculated_range[1]:
                        new_ranges.append([condition_right+1,calculated_range[1]])
                #left > acc
                if condition_right == 'acc':
                    if range[0] >= condition_left:
                        new_ranges.append(range)
                    if range[0] < condition_left <= range[1]:
                        new_ranges.append([condition_left, range[1]])
                    if calculated_range[1] < condition_left:
                        new_ranges.append(calculated_range)
                    if calculated_range[0] < condition_left <= calculated_range[1]:
                        new_ranges.append([calculated_range[0], condition_left-1])

        new_ranges.sort(key=lambda r: r[0])
        new_ranges_merged = []

        for left, right in new_ranges:
            if new_ranges_merged and left <= new_ranges_merged[-1][1] + 1:
                new_ranges_merged[-1][1] = max(new_ranges_merged[-1][1], right)
            else:
                new_ranges_merged.append([left, right])

        ranges = new_ranges_merged

    print(ranges)
    print(len(ranges))
    sum = 0
    for range in ranges:
        sum += range[1] + 1 - range[0]
    print(sum)
