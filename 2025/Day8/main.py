from math import isqrt
import heapq

# with open('input.txt', 'r', encoding='utf-8') as file:
#     input = file.read().splitlines()

#     #list for the circutes(sets)
#     #map to know if a vertex is part of a circuit(set)

#     #calc all edges(maybe?) -> store 1000 smallest

#     #connect vertexes fo each edge
#     #iterate through the circutes and find smallest 3
#     #multipley their sizes together and get output

#     edges = []
#     vertex_to_circuit = {}

#     for i, vertex in enumerate(input[:-1]):
#         v_x, v_y, v_z = list(map(int,vertex.split(',')))

#         for v_2 in input[i+1:]:
#             v2_x, v2_y, v2_z = list(map(int,v_2.split(',')))
#             distance = isqrt(pow(v2_x-v_x, 2) + pow(v2_y-v_y, 2) + pow(v2_z-v_z, 2)) 
#             edges.append([distance, vertex, v_2])

#     heapq.heapify(edges)

#     for i in range(1000):
#         edge = heapq.heappop(edges)
#         v1_circuit = vertex_to_circuit.get(edge[1], None)
#         v2_circuit = vertex_to_circuit.get(edge[2], None)

#         if v1_circuit and v2_circuit:
#             v1_circuit.update(v2_circuit)
#             for vertex in v2_circuit:
#                 vertex_to_circuit[vertex] = v1_circuit
#         if v1_circuit and not v2_circuit:
#             v1_circuit.add(edge[2])
#             vertex_to_circuit[edge[2]] = v1_circuit
#         if not v1_circuit and v2_circuit:
#             v2_circuit.add(edge[1])
#             vertex_to_circuit[edge[1]] = v2_circuit
#         if not v1_circuit and not v2_circuit:
#             new_circuit = {edge[1], edge[2]}
#             vertex_to_circuit[edge[1]] = new_circuit
#             vertex_to_circuit[edge[2]] = new_circuit

#     # print(vertex_to_circuit)
#     print(edges)
#     circuits = list(map(len,set(map(frozenset,vertex_to_circuit.values()))))
#     heapq.heapify_max(circuits)
#     first = heapq.heappop_max(circuits)
#     second = heapq.heappop_max(circuits)
#     third = heapq.heappop_max(circuits)

#     print(first*second*third)


#part 2

with open('input.txt', 'r', encoding='utf-8') as file:
    input = file.read().splitlines()

    #list for the circutes(sets)
    #map to know if a vertex is part of a circuit(set)

    #calc all edges(maybe?) -> store 1000 smallest

    #connect vertexes fo each edge
    #iterate through the circutes and find smallest 3
    #multipley their sizes together and get output

    edges = []
    vertex_to_circuit = {}

    for i, vertex in enumerate(input[:-1]):
        v_x, v_y, v_z = list(map(int,vertex.split(',')))

        for v_2 in input[i+1:]:
            v2_x, v2_y, v2_z = list(map(int,v_2.split(',')))
            distance = isqrt(pow(v2_x-v_x, 2) + pow(v2_y-v_y, 2) + pow(v2_z-v_z, 2)) 
            edges.append([distance, vertex, v_2])


    last_edge_computed = None
    heapq.heapify(edges)
    while edges:
        edge = heapq.heappop(edges)
        v1_circuit = vertex_to_circuit.get(edge[1], None)
        v2_circuit = vertex_to_circuit.get(edge[2], None)

        if v1_circuit and edge[1] in v1_circuit and edge[2] in v1_circuit:
            continue

        last_edge_computed = edge

        if v1_circuit and v2_circuit:
            v1_circuit.update(v2_circuit)
            for vertex in v2_circuit:
                vertex_to_circuit[vertex] = v1_circuit
        if v1_circuit and not v2_circuit:
            v1_circuit.add(edge[2])
            vertex_to_circuit[edge[2]] = v1_circuit
        if not v1_circuit and v2_circuit:
            v2_circuit.add(edge[1])
            vertex_to_circuit[edge[1]] = v2_circuit
        if not v1_circuit and not v2_circuit:
            new_circuit = {edge[1], edge[2]}
            vertex_to_circuit[edge[1]] = new_circuit
            vertex_to_circuit[edge[2]] = new_circuit

    # print(vertex_to_circuit)
    print(last_edge_computed)
    print(f"last 2 vertexes's x values multiplied: {int(last_edge_computed[1].split(',')[0])*int(last_edge_computed[2].split(',')[0])}")