from collections import deque

#part 1
with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    max_rect_area = 0
    for i, corner_1 in enumerate(input[:-1]):
        for corner_2 in input[i+1:]:
            corner_1_x, corner_1_y = list(map(int,corner_1.split(',')))
            corner_2_x, corner_2_y = list(map(int,corner_2.split(',')))
            left_x, right_x = min(corner_1_x, corner_2_x), max(corner_1_x, corner_2_x)
            top_y, bottom_y = min(corner_1_y, corner_2_y), max(corner_1_y, corner_2_y)

           
            max_rect_area = max(max_rect_area, (right_x-left_x+1)*(bottom_y-top_y+1))

    print(max_rect_area)


#part 2
#idea: create a map with values 0, connect the corners and draw a line(put each coord in line in a seet), Start a dfs outside that doesnt go through the bounderies (if next coord is in boundary set, dont process next coord)
# then we create an prefix sum map
#iterate through each possible squares and check if their inside sum > 0

with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    # print(input)
    #input iteration to set before map createion
    coord_map = []
    boundary_set = set()
    max_x = 0
    max_y = 0
    for i in range(-1,len(input)-1):
        square_x, square_y = list(map(int,input[i].split(',')))
        square_next_x, square_next_y = list(map(int,input[i+1].split(',')))
        max_x = max(max_x, square_x)
        max_y = max(max_y, square_y)
        for y in range(min(square_y,square_next_y), max(square_next_y,square_y)+1, 1):
            for x in range(min(square_x,square_next_x), max(square_next_x,square_x)+1, 1):
                boundary_set.add((y,x))
                # print(f'adding: {y},{x}')
    print(boundary_set)

    #we dont necessarly need to keep track of each coord we can just create a prefix map for only the needed boundary coords, but we still need to iterate through 
    # coord_map = [[0]*(max_x+1) for _ in range(max_y+1)]
    # print(coord_map)
    # job_queue = deque()
    # job_queue.append((0,0))
    # while job_queue:
    #     current_y, current_x = job_queue.popleft()
    #     for dif in [(1,0), (-1,0), (0,1), (0,-1)]:
    #         neighbor_y, neighbor_x = (current_y + dif[0], current_x+dif[1])
    #         if not 0 <= neighbor_y <= max_y or not 0 <= neighbor_x <= max_x:
    #             continue
    #         if (neighbor_y, neighbor_x) not in boundary_set and coord_map[neighbor_y][neighbor_x] != 1:
    #             job_queue.append((neighbor_y, neighbor_x))
    #             coord_map[neighbor_y][neighbor_x] = 1

    # # print(coord_map)
    # print("\n".join( ["".join(map(str,line)) for line in coord_map]))

    #create prefix sum map, could be both a list and a dict
    sum_map = {}
    for y in range(max_y+1):
        for x in range(max_x+1):
            # above = sum_map.get((y-1,x),0)
            # left = sum_map.get((y,x-1),0)
            # behind = sum_map.get((y-1,x-1),0)
            # sum_map[(y,x)] = above + left - behind + 1 #coord_map[y][x]
            print((x,y))
    
    # for y in range(len(coord_map)):
    #     for x in range(len(coord_map[y])):
    #        print(sum_map[(y,x)], end=', ')
    #     print()
    print(sum_map)


#28 - 26 - 19 + 17 =45 - 45

    #check for max rect inside boundary:
    max_rect_area = 0
    final_corner_1 = 0
    final_corner_2 = 0
    for i, corner_1 in enumerate(input[:-1]):
        for corner_2 in input[i+1:]:
            corner_1_x, corner_1_y = list(map(int,corner_1.split(',')))
            corner_2_x, corner_2_y = list(map(int,corner_2.split(',')))
            left_x, right_x = min(corner_1_x, corner_2_x), max(corner_1_x, corner_2_x)
            top_y, bottom_y = min(corner_1_y, corner_2_y), max(corner_1_y, corner_2_y)

            main = sum_map.get((bottom_y, right_x))
            above = sum_map.get((top_y-1, right_x),0)
            left = sum_map.get((bottom_y, left_x-1),0)
            behind = sum_map.get((top_y-1,left_x-1),0)

            if main - above - left + behind == 0:
                max_rect_area = max(max_rect_area, (right_x-left_x+1)*(bottom_y-top_y+1))

    print(max_rect_area)
    print(f'chosen corners: {final_corner_1} and {final_corner_2}')


































































#had a cool idea to make the rectangle outline, but it doesnt work for concave shpaes
#part 2
# with open('example_input.txt', 'r', encoding='utf-8') as file:
#     input = file.read().splitlines()

#     min_x_idx = 0
#     min_x_value = int(input[0].split(',')[0])
#     for i in range(1,len(input)):
#         x_value = int(input[i].split(',')[0])
#         if x_value < min_x_value:
#             min_x_value = x_value
#             min_x_idx = i

#     ranges = []

#     iteration = 0 ##think about it 0 oe 3 is the default value
#     base_idx = i
#     base = list(map(int,input[base_idx].split(',')))  #we'll have to start from the smalles x value's vertex
#     range = [base[0], base[0], base[1], base[1]]
#     left_idx = -1
#     right_idx = 1
#     left = list(map(int,input[left_idx].split(',')))
#     right = list(map(int,input[right_idx].split(',')))
#     prev_left = base
#     prev_right = base
    
#     while iteration < len(input):
#         #exapinding x toward left and right,  if none of them expands we shrik x as much as we can without changing y
#         if (left[1] == range[2]) and  (left[0] < range[0] or left[0] > range[1]):
#             #expand left
#             while left[0] < range[0]:
#                 range[0] = left[0]
#                 left_idx -= 1
#                 prev_left = left
#                 left = list(map(int,input[left_idx].split(',')))
#                 iteration += 1

#             while left[0] > range[1]:
#                 range[1] = left[0]
#                 left_idx -= 1
#                 prev_left = left
#                 left = list(map(int,input[left_idx].split(',')))
#                 iteration += 1

#         if (right[1] == range[2]) and  (right[0] < range[0] or right[0] > range[1]):
#             #expand right
#             while right[0] < range[0]:
#                 range[0] = right[0]
#                 right_idx += 1
#                 prev_right = right
#                 right = list(map(int,input[right_idx].split(',')))
#                 iteration += 1

#             while right[0] > range[1]:
#                 range[1] = right[0]
#                 right_idx += 1
#                 prev_right = right
#                 right = list(map(int,input[right_idx].split(',')))
#                 iteration += 1

#         #todo: shrink
#         while left[0] > range[0] and prev_left[0] == range[0] and left[1] == range[2]:
#             prev_left = left
#             range[0] = left[0]
#             left_idx -= 1
#             left = list(map(int,input[left_idx].split(',')))
#             iteration += 1
        
#         while left[0] < range[1] and prev_left[0] == range[1] and left[1] == range[2]:
#             prev_left = left
#             range[1] = left[0]
#             left_idx -= 1
#             left = list(map(int,input[left_idx].split(',')))
#             iteration += 1

#         while right[0] > range[0] and prev_right[0] == range[0] and right[1] == range[2]:
#             prev_right = right
#             range[0] = right[0]
#             right_idx += 1
#             right = list(map(int,input[right_idx].split(',')))
#             iteration += 1
        
#         while right[0] < range[1] and prev_right[0] == range[1] and right[1] == range[2]:
#             prev_right = right
#             range[1] = right[0]
#             right_idx += 1
#             right = list(map(int,input[right_idx].split(',')))
#             iteration += 1


        
#         #expaning y towards the smallest y of left and right.
#         original_left_x = left[0]
#         original_right_x = right[0]

        
#         while (left[1] >= right[1] > range[3] and right[0] == original_right_x) or (right[1] >= left[1] > range[3] and left[0] == original_right_x):
#             while right[1] < left[1] and right[1] > range[3] and right[0] == original_right_x:
#                 range[3] = right[1]
#                 right_idx += 1
#                 prev_right = right
#                 right = list(map(int,input[right_idx].split(',')))
#                 iteration += 1

#             while left[1] < right[1] and left[1] > range[3] and left[0] == original_left_x:
#                 range[3] = left[1]
#                 left_idx -= 1
#                 prev_left = left
#                 left = list(map(int,input[left_idx].split(',')))
#                 iteration += 1

#             while right[1] == left[1] and left[0] == original_left_x and right[0] == original_right_x:
#                 range[3] = right[1]
#                 right_idx += 1
#                 left_idx -= 1
#                 prev_left = left
#                 left = list(map(int,input[left_idx].split(',')))
#                 prev_right = right
#                 right = list(map(int,input[right_idx].split(',')))
#                 iteration += 2

#         ranges.append(range)
#         range = [range[1], range[1], range[3], range[3]]



#         #check if the next one after the expanded would change x. if not expand y again to the smallest
#         #if it changes, than add to ranges and restart cycle.
#     print(ranges)