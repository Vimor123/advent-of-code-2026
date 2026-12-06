input_file = open("input.txt")

nodes = {}

for line in input_file:
    node, neighbours = line.strip().split("-")
    neighbours = neighbours.split(",")

    if node not in nodes:
        nodes[node] = neighbours
    else:
        for neighbour in neighbours:
            if neighbour not in nodes[node]:
                nodes[node].append(neighbour)

    for neighbour in neighbours:
        if neighbour not in nodes:
            nodes[neighbour] = [node]
        else:
            if node not in nodes[neighbour]:
                nodes[neighbour].append(node)

input_file.close()

corners = []
for node, neighbours in nodes.items():
    if len(neighbours) == 2:
        corners.append(node)


corner_distances = {}
for corner in corners:
    corner_distances[corner] = {corner : 0}
    q = []
    for neighbour in nodes[corner]:
        q.append(neighbour)
        corner_distances[corner][neighbour] = 1
    while len(q) > 0:
        v = q.pop(0)
        for neighbour in nodes[v]:
            if neighbour not in corner_distances[corner]:
                corner_distances[corner][neighbour] = corner_distances[corner][v] + 1
                q.append(neighbour)

for node in list(nodes.keys()):
    corner_distance = corner_distances[corners[0]][node]
    all_same = True
    for corner in corners:
        if corner_distances[corner][node] != corner_distance:
            all_same = False
    if all_same:
        print(node)
        break
