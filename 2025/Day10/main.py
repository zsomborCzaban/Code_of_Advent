from collections import deque

#part 1 -- brute force, todo: look for more optimal solutions
with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()


    sum = 0
    for line in input:
        edges = [list(map(int,lights[1:-1].split(','))) for lights in line.split(' ')[1:-1]]
        goal = [0 if char == '.' else 1 for char in line.split(' ')[0][1:-1]]
        start_state = [0 for _ in goal]

        job_queue = deque()
        job_queue.append((start_state, 0))
        solution_found = False
        iterations_took = 0

        #print(f'edges: {edges}')

        while True:
            state, iteration = job_queue.popleft()
            for edge in edges:
                #print(f'current edge: {edge}')
                new_state = state.copy()
                for idx in edge:
                    #print(f'current idx: {idx}')
                    new_state[idx] = 0 if new_state[idx] == 1 else 1
                #print(f'new state: {new_state}, target state: {goal}, iteration: {iteration+1}')
                job_queue.append((new_state, iteration+1))
                if new_state == goal:
                    solution_found = True
                    iterations_took = iteration + 1
            if solution_found:
                break

        sum += iterations_took
                


    print(f'part 1 sum: {sum}')   

#part 2 -- brute force, todo: look for more optimal solutions
#idea - represent the problem as set of equations. numbers on the goal [1, 4, 12, 43] mean how many times a button has to be pressed that includes that index
#multiple nbuttons can include the same index. so if we call button (0,1) -> A, button (1,2) -> B button (2,3) -> C
#than we would get: A = 1, A + B = 4, C + B = 12, C = 43. now this obviously has no solutions.
#in our task what happens if one of our lines have no solution? I dont know. Probably theres none, so we wont have to worry about it due to the nature of the task but i still wonder.
#altough mutliple and posotive or not iniger solutions are also possible and we do have to take them into account.

#the implementation of said solution will come later, i have to get familiar with equation libraries in python (and in general) and its already 3am
with open('example_input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()


    sum = 0
    for line in input:
        edges = [list(map(int,lights[1:-1].split(','))) for lights in line.split(' ')[1:-1]]
        goal = list(map(int,line.split(' ')[-1][1:-1].split(',')))
        print(goal)
        start_state = [0 for _ in goal]

        job_queue = deque()
        job_queue.append((start_state, 0))
        solution_found = False
        iterations_took = 0

        #print(f'edges: {edges}')

        while True:
            state, iteration = job_queue.popleft()
            for edge in edges:
                #print(f'current edge: {edge}')
                new_state = state.copy()
                is_valid_state = True
                for idx in edge:
                    #print(f'current idx: {idx}')
                    new_state[idx] += 1
                    if new_state[idx] > goal[idx]:
                        is_valid_state = False
                #print(f'new state: {new_state}, target state: {goal}, iteration: {iteration+1}')
                if is_valid_state:
                    job_queue.append((new_state, iteration+1))
                if new_state == goal:
                    solution_found = True
                    iterations_took = iteration + 1
            if solution_found:
                break

        sum += iterations_took
                


    print(f'part 2 sum: {sum}')   