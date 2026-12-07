#part 1
with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    graph = {}
    corners = set()
    for line in input:
        original_vertex = int(line.split('-')[0])
        neighbouring_vertecies = line.split('-')[1].split(',')
        for neighbouring_vertex in neighbouring_vertecies:
            original_vertex_set = graph.setdefault(original_vertex, set())
            original_vertex_set.add(int(neighbouring_vertex))
            if len(original_vertex_set) == 2:
                corners.add(original_vertex)
            if len(original_vertex_set) > 2:
                corners.discard(original_vertex)

            neighbouring_vertex_set = graph.setdefault(int(neighbouring_vertex), set())
            neighbouring_vertex_set.add(original_vertex)
            if len(neighbouring_vertex_set) == 2:
                corners.add(int(neighbouring_vertex))
            if len(neighbouring_vertex_set) > 2:
                corners.discard(int(neighbouring_vertex))

    print(graph)
    print(corners)
    print(6 in corners)

    middle = None
    is_middle_found = False
    visited_vertecies = set()
    current_queue = set(corners)
    while len(current_queue) > 0:
        next_queue = set()
        next_second_hit_queue = set()
        next_third_hit_queue = set()
        for outer_vertex in current_queue:
            for vertex in graph.get(outer_vertex):
                if vertex in visited_vertecies:
                    continue
                if vertex in next_queue:
                    if vertex in next_second_hit_queue:
                        if vertex in next_third_hit_queue:
                            middle = vertex
                            is_middle_found = True
                            break
                        next_third_hit_queue.add(vertex)
                    next_second_hit_queue.add(vertex)
                next_queue.add(vertex)

            if is_middle_found:
                break
        if is_middle_found:
            break
        visited_vertecies.update(next_queue)
        current_queue = next_queue            
    print(middle)

#part 2
from collections import deque


def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        vertex = queue.popleft()

        for neighbour in graph[vertex]:
            if neighbour not in distances:
                distances[neighbour] = distances[vertex] + 1
                queue.append(neighbour)

    return distances


# Find two adjacent corners
corner_a = next(iter(corners))
dist_a = bfs(corner_a)

corner_b = min(corners - {corner_a}, key=lambda v: dist_a[v])
dist_b = bfs(corner_b)

L = dist_a[corner_b]


# Calculate relative coordinates
def get_coordinates(vertex):
    x = (dist_a[vertex] - dist_b[vertex] + L) // 2
    y = (dist_a[vertex] + dist_b[vertex] - L) // 2

    return x, y


# All eight possible rotations and reflections
def orientations(x, y):
    return [
        ( x,  y),
        ( x, -y),
        (-x,  y),
        (-x, -y),
        ( y,  x),
        ( y, -x),
        (-y,  x),
        (-y, -x)
    ]


p1 = orientations(*get_coordinates(1))
p2 = orientations(*get_coordinates(2))
p3 = orientations(*get_coordinates(3))
target = orientations(*get_coordinates(2026))


# Find the correct orientation and translation
for i in range(8):
    dx = 47 - p1[i][0]
    dy = 30 - p1[i][1]

    if (p2[i][0] + dx, p2[i][1] + dy) != (29, 59):
        continue

    if (p3[i][0] + dx, p3[i][1] + dy) != (56, 35):
        continue

    x = target[i][0] + dx
    y = target[i][1] + dy

    print(f"{x},{y}")
    break
else:
    print("No matching orientation found")