from collections import deque

#part 1
with open('C:\\master\\gits\\Code_of_Advent\\2025\\Day4\\input.txt', 'r', encoding='utf-8') as file:
    paper_map = file.read().splitlines()

    neighbouring_coords = [[-1,-1], [-1,0], [-1,1], [1,-1], [1,0], [1,1], [0,-1], [0,1], ]
    accessable_papers = 0

    for y in range(len(paper_map)):
        for x in range(len(paper_map[y])):
            if paper_map[y][x] != '@':
                continue

            paper_neighbour = 0
            #print(f'coords: {x},{y}')
            #check neighbous
            for neighbour_coord in neighbouring_coords:
                new_x = x + neighbour_coord[0]
                new_y = y + neighbour_coord[1]
                if new_x >= 0 and new_x < len(paper_map[y]) and new_y >= 0 and new_y < len(paper_map):
                    if paper_map[new_y][new_x] == '@':
                        paper_neighbour += 1
                        if paper_neighbour > 3:
                            break
            if paper_neighbour < 4:
                # print(f'found accessable paper: {x},{y}')
                accessable_papers += 1

    print(accessable_papers)

#part 2
with open('C:\\master\\gits\\Code_of_Advent\\2025\\Day4\input.txt', 'r', encoding='utf-8') as file:
    paper_map = list(map(list, file.read().splitlines()))
    print(paper_map)

    neighbouring_coords = [[-1,-1], [-1,0], [-1,1], [1,-1], [1,0], [1,1], [0,-1], [0,1], ]
    removed_paper = 0
    job_queue = deque()
    # neighbour_matrix = [[0]*len(paper_map[0])]*len(paper_map)
    neighbour_matrix = [[0]*len(paper_map[0]) for _ in paper_map]
    # print(neighbour_matrix)

    for y in range(len(paper_map)):
        for x in range(len(paper_map[y])):
            if paper_map[y][x] != '@':
                continue

            paper_neighbour = 0
            #check neighbous
            for neighbour_coord in neighbouring_coords:
                new_x = x + neighbour_coord[0]
                new_y = y + neighbour_coord[1]
                if new_x >= 0 and new_x < len(paper_map[y]) and new_y >= 0 and new_y < len(paper_map):
                    if paper_map[new_y][new_x] == '@':
                        paper_neighbour += 1

            neighbour_matrix[y][x] = paper_neighbour
            if paper_neighbour < 4:
                #print(f'found accessable paper: {x},{y}')
                job_queue.append([x,y])

    # print(neighbour_matrix)

    for elements in job_queue:
        paper_map[elements[1]][elements[0]] = '.'

    while len(job_queue) != 0:
        x, y = job_queue.popleft()
        # print(f'coords gottem from job: {x},{y}')

        for neighbour_coord in neighbouring_coords:
            new_x = x + neighbour_coord[0]
            new_y = y + neighbour_coord[1]
            if new_x >= 0 and new_x < len(paper_map[y]) and new_y >= 0 and new_y < len(paper_map):
                if paper_map[new_y][new_x] == '@':
                    # print(f'neighbour matrix before sub: {neighbour_matrix}')
                    neighbour_matrix[new_y][new_x] = neighbour_matrix[new_y][new_x] - 1
                    # print(neighbour_matrix[new_y][new_x])
                    # print(f'neighbour matrix after sub: {neighbour_matrix}')
                    # print(f'substracting from: {new_x},{new_y} where the point is: {paper_map[new_y][new_x]}')
                    if neighbour_matrix[new_y][new_x] < 4:
                        paper_map[new_y][new_x] = '.'
                        job_queue.append([new_x, new_y])
        removed_paper += 1
        


    print(removed_paper)
    # print(neighbour_matrix)
    print("\n".join("".join(row) for row in paper_map))
