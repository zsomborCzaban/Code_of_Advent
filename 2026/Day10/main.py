from collections import deque

#part 1 
with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    print(input)
    maps = [[]]
    robots = [[]]  # x,y coords
    j = 0
    for line in input:
        if line == '':
            maps.append([])
            robots.append([])
            j = 0
            continue

        for i, char in enumerate(line):
            if char == '@':
                robots[-1].append((i,j))

        maps[-1].append(line)
        j += 1

    print(maps)
    print(robots)

    total_instructions = 0
    for n, map in enumerate(maps):

        map_iteration = 0
        safe_places_found = set()
        for robot in robots[n]:
            job_queue = deque()
            job_queue.append((robot,0))
            s_found = False
            visited_coords = {robot}

            while not s_found and job_queue:
                pos, iteration = job_queue.popleft()
                for neighbour_diff in [(1,0), (-1,0), (0,1), (0,-1)]:
                    neighbour_x, neighbour_y = pos[0] + neighbour_diff[0], pos[1] + neighbour_diff[1]
                    if (neighbour_x,neighbour_y) not in visited_coords:
                        visited_coords.add((neighbour_x,neighbour_y))

                        if map[neighbour_y][neighbour_x] == '.' or map[neighbour_y][neighbour_x] == '@':
                            job_queue.append(((neighbour_x,neighbour_y),iteration+1))

                        if map[neighbour_y][neighbour_x] == 'S':
                            s_found = True
                            map_iteration += iteration + 1
                            safe_places_found.add((neighbour_x, neighbour_y))
                            break
        total_instructions = total_instructions*map_iteration if total_instructions != 0 else map_iteration
        if len(safe_places_found) < len(robots[n]):
            print(f'at least 2 robots is in the same safeplace')

    print(total_instructions)
            


#part 2  - same apprach as part 1, but instead of doing dfs one by one, we'll just do 1 big dfs and isntead of tracking visited tiles we'll track visited positions.
# there's always 4 moves possible: up donw left or right, but if it leads to a robot position combination that we've seen before (if it doesnt change, than weve seen it), than we skip that move to try to minimize our unnecesary compute
# i hope that will be efficent enough    

#what would happen if 2 robots would want to move to the same tile? is that an invalid movement or 1 jsut wouldnt move? the question doesnt specify but since none of the robots occupied the same 2 safe place in the first task, ill just assume that they wont cross paths for now.
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    print(input)
    maps = [[]]
    robots = [[]]  # x,y coords
    j = 0
    for line in input:
        if line == '':
            maps.append([])
            robots.append([])
            j = 0
            continue

        for i, char in enumerate(line):
            if char == '@':
                robots[-1].append((i,j))

        maps[-1].append(line)
        j += 1

    print(maps)
    print(robots)

    total_instructions = 0
    for n, map in enumerate(maps):

        iteration = 0
        safe_places_found = set() # not a guaranteed check anymore
        job_queue = deque()
        job_queue.append((tuple(robots[n]),0))
        solution_found = False
        visited_positions = {tuple(robots[n])}

        while not solution_found and job_queue:
            current_robots, iteration = job_queue.popleft()
            print(f'current iteration: {iteration}')
            for x_diff, y_diff in [(1,0), (-1,0), (0,1), (0,-1)]:
                #neighbour_robots = tuple( [((robot[0] + x_diff, robot[1] + y_diff) if )for robot in current_robots])
                new_robots_pos_list = []
                for robot in current_robots:
                    new_x, new_y = robot[0] + x_diff, robot[1] + y_diff
                    if map[new_y][new_x] == '.' or map[new_y][new_x] == '@' or map[new_y][new_x] == 'S':
                        new_robots_pos_list.append((new_x,new_y))
                    else:
                        new_robots_pos_list.append(robot)
                neighbour_robots = tuple(new_robots_pos_list) # we could check for collision

                if neighbour_robots in visited_positions:
                    continue
                visited_positions.add(neighbour_robots)

                job_queue.append((neighbour_robots, iteration+1))
                #add to queue, check if we found solution

                solution_found = True
                for robot in neighbour_robots:
                    if map[robot[1]][robot[0]] != 'S':
                        solution_found = False

                if solution_found:
                    break


        print(iteration+1)
        total_instructions = total_instructions*(iteration+1) if total_instructions != 0 else (iteration+1)
        if len(safe_places_found) < len(robots[n]):
            print(f'at least 2 robots is in the same safeplace')

    print(total_instructions)
            

