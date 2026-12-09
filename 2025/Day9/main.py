#part 1
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    max_rect_area = 0
    for i, corner_1 in enumerate(input[:-1]):
        for corner_2 in input[i+1:]:
            max_rect_area = max(max_rect_area, (abs(int(corner_1.split(',')[0])-int(corner_2.split(',')[0]))+1)*(abs(int(corner_1.split(',')[1])-int(corner_2.split(',')[1]))+1))

    print(max_rect_area)

#part 2
with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    min_x_idx = 0
    min_x_value = int(input[0].split(',')[0])
    for i in range(1,len(input)):
        x_value = int(input[i].split(',')[0])
        if x_value < min_x_value:
            min_x_value = x_value
            min_x_idx = i

    ranges = []

    iteration = 0 ##think about it 0 oe 3 is the default value
    base_idx = i
    base = list(map(int,input[base_idx].split(',')))  #we'll have to start from the smalles x value's vertex
    range = [base[0], base[0], base[1], base[1]]
    left_idx = -1
    right_idx = 1
    left = list(map(int,input[left_idx].split(',')))
    right = list(map(int,input[right_idx].split(',')))
    prev_left = base
    prev_right = base
    
    while iteration < len(input):
        #exapinding x toward left and right,  if none of them expands we shrik x as much as we can without changing y
        if (left[1] == range[2]) and  (left[0] < range[0] or left[0] > range[1]):
            #expand left
            while left[0] < range[0]:
                range[0] = left[0]
                left_idx -= 1
                prev_left = left
                left = list(map(int,input[left_idx].split(',')))
                iteration += 1

            while left[0] > range[1]:
                range[1] = left[0]
                left_idx -= 1
                prev_left = left
                left = list(map(int,input[left_idx].split(',')))
                iteration += 1

        if (right[1] == range[2]) and  (right[0] < range[0] or right[0] > range[1]):
            #expand right
            while right[0] < range[0]:
                range[0] = right[0]
                right_idx += 1
                prev_right = right
                right = list(map(int,input[right_idx].split(',')))
                iteration += 1

            while right[0] > range[1]:
                range[1] = right[0]
                right_idx += 1
                prev_right = right
                right = list(map(int,input[right_idx].split(',')))
                iteration += 1

        #todo: shrink
        while left[0] > range[0] and prev_left[0] == range[0] and left[1] == range[2]:
            prev_left = left
            range[0] = left[0]
            left_idx -= 1
            left = list(map(int,input[left_idx].split(',')))
            iteration += 1
        
        while left[0] < range[1] and prev_left[0] == range[1] and left[1] == range[2]:
            prev_left = left
            range[1] = left[0]
            left_idx -= 1
            left = list(map(int,input[left_idx].split(',')))
            iteration += 1

        while right[0] > range[0] and prev_right[0] == range[0] and right[1] == range[2]:
            prev_right = right
            range[0] = right[0]
            right_idx += 1
            right = list(map(int,input[right_idx].split(',')))
            iteration += 1
        
        while right[0] < range[1] and prev_right[0] == range[1] and right[1] == range[2]:
            prev_right = right
            range[1] = right[0]
            right_idx += 1
            right = list(map(int,input[right_idx].split(',')))
            iteration += 1


        
        #expaning y towards the smallest y of left and right.
        original_left_x = left[0]
        original_right_x = right[0]

        
        while (left[1] >= right[1] > range[3] and right[0] == original_right_x) or (right[1] >= left[1] > range[3] and left[0] == original_right_x):
            while right[1] < left[1] and right[1] > range[3] and right[0] == original_right_x:
                range[3] = right[1]
                right_idx += 1
                prev_right = right
                right = list(map(int,input[right_idx].split(',')))
                iteration += 1

            while left[1] < right[1] and left[1] > range[3] and left[0] == original_left_x:
                range[3] = left[1]
                left_idx -= 1
                prev_left = left
                left = list(map(int,input[left_idx].split(',')))
                iteration += 1

            while right[1] == left[1] and left[0] == original_left_x and right[0] == original_right_x:
                range[3] = right[1]
                right_idx += 1
                left_idx -= 1
                prev_left = left
                left = list(map(int,input[left_idx].split(',')))
                prev_right = right
                right = list(map(int,input[right_idx].split(',')))
                iteration += 2

        ranges.append(range)
        range = [range[1], range[1], range[3], range[3]]


        #check if the next one after the expanded would change x. if not expand y again to the smallest
        #if it changes, than add to ranges and restart cycle.

    print(ranges)