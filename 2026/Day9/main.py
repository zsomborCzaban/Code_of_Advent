from collections import deque


def connectsInto(base_coords, neighbour_coords):  # expects y,x coords - return 'connects' if connects, return 'doesnt connect' if doesnt connect, returns 'cant tell' if cant tell
    difference_coords = (base_coords[0] - neighbour_coords[0], base_coords[1] - neighbour_coords[1]) 

    neighbour = input[neighbour_coords[0]][neighbour_coords[1]][0]
    neighbour_direction = '?'

    match difference_coords:
        case (0,-1):
            neighbour_direction = 'right'
        case (0,1):
            neighbour_direction = 'left'
        case (-1,0):
            neighbour_direction = 'down'
        case (1,0):
            neighbour_direction = 'up'

    if neighbour == '.' or neighbour_direction == '?':
        return 'cant tell'
    if neighbour_direction == 'left' and (neighbour == 'L' or neighbour == 'F' or neighbour == '-' ):
        return 'connects'
    if neighbour_direction == 'right' and (neighbour == '7' or neighbour == 'J' or neighbour == '-' ):
        return 'connects'
    if neighbour_direction == 'up' and (neighbour == '7' or neighbour == 'F' or neighbour == '|' ):
        return 'connects'
    if neighbour_direction == 'down' and (neighbour == 'L' or neighbour == 'J' or neighbour == '|' ):
        return 'connects'

    return 'doesnt connect'


def get_base_value(char):
    match char:
        case '|':
            return 2
        case '-':
            return 3
        case 'F':
            return 5
        case '7':
            return 7
        case 'L':
            return 11
        case 'J':
            return 13
        case _:
            return 0
    
#part 1 
with open('input.txt', 'r', encoding='utf-8') as file:
    input = [ list([element, True] for element in line) for line in file.read().splitlines()]

    print(input)

    job_queue = deque()
    for y in range(len(input)):
        for x in range(len(input[y])):
            if input[y][x][0] == '.':
                job_queue.append((y,x))

    print(job_queue)
    while job_queue:
        vertex = job_queue.pop()
        input[vertex[0]][vertex[1]][1] = False
        neighbour_connections = []
        #print(f'vertex: {vertex[0]},{vertex[1]} and their sum: {vertex[0] + vertex[1]}')

        for difference_coords in [(0,1), (0,-1),(1,0),(-1,0)]:
            neighbour_y = vertex[0] + difference_coords[0]
            neighbour_x = vertex[1] + difference_coords[1]

            if not 0 <= neighbour_y < len(input) or not 0 <= neighbour_x < len(input[neighbour_y]):
                print(f'coord: {neighbour_y},{neighbour_x} is invalid')
                neighbour_connections.append('doesnt connect')
                continue
            print(f'vertex: {vertex[0]},{vertex[1]}, its neighbour {neighbour_y},{neighbour_x} is: {input[neighbour_y][neighbour_x][0]}')
            neighbour_connections.append(connectsInto(vertex, (neighbour_y, neighbour_x)))

        print(f'for vertex: {vertex[0]},{vertex[1]} we got {neighbour_connections}')
        right, left, down, up = neighbour_connections
        if (right == 'connects' and left == 'connects') or (up == 'doesnt connect' and down == 'doesnt connect'):
            input[vertex[0]][vertex[1]][0] = '-'
        if (up == 'connects' and down == 'connects') or (left == 'doesnt connect' and right == 'doesnt connect'):
            input[vertex[0]][vertex[1]][0] = '|'
        
        if (up == 'connects' and left == 'connects') or (down == 'doesnt connect' and right == 'doesnt connect'):
            input[vertex[0]][vertex[1]][0] = 'J'
        if (up == 'connects' and right == 'connects') or (down == 'doesnt connect' and left == 'doesnt connect'):
            input[vertex[0]][vertex[1]][0] = 'L'
        if (down == 'connects' and right == 'connects') or (left == 'doesnt connect' and up == 'doesnt connect'):
            input[vertex[0]][vertex[1]][0] = 'F'
        if (down == 'connects' and left == 'connects') or (up == 'doesnt connect' and right == 'doesnt connect'):
            input[vertex[0]][vertex[1]][0] = '7'
        

        #update neighbours if changed, and self in  queue
        if input[vertex[0]][vertex[1]][0] != '.':
            print(f'changed {vertex[0]},{vertex[1]} to {input[vertex[0]][vertex[1]][0]}')
            for difference_coords in [(0,1), (0,-1),(1,0),(-1,0)]:
                neighbour_y, neighbour_x = vertex[0] + difference_coords[0], vertex[1] + difference_coords[1]
                if 0 <= neighbour_y < len(input) and 0 <= neighbour_x < len(input[neighbour_y]):
                    if input[neighbour_y][neighbour_x][1] == False and input[neighbour_y][neighbour_x][0] == '.':
                        input[neighbour_y][neighbour_x][1] = True
                        job_queue.append((neighbour_y,neighbour_x))

    # input = "\n".join("".join(list(element[0] for element in line)) for line in input)
    print(input)


    sum = 0
    for i, line in enumerate(input):
        for j, vertex in enumerate(line):
            vertex_value = vertex[0]
            base_value = get_base_value(vertex_value)
            sum += base_value * (1 + i + j*1000)
    print(sum)

            




    



    #map each point + is_in_the_queue
    #job_queue

    #does connect into helper func

    #we tierate through each point, check for each direction, 
    # if is inbetween 2 connections or 1 connection and 2 not connection from the sides. 
    # if yes- we update it in the map, and put the enigbours in the amp if they are not already in it
    #  |
    #  v
    #  map is constructed
    # iterate through the map, and calulcate pronting time