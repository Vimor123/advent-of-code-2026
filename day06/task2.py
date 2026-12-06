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

corners = ["1", "2", "3"]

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

coordinates = {}
coordinates["1"] = (47, 30)
coordinates["2"] = (29, 59)
coordinates["3"] = (56, 35)

for i in range(len(corners)):
    for j in range(len(corners)):
        if corner_distances[corners[i]][corners[j]] != (abs(coordinates[corners[i]][0] - coordinates[corners[j]][0]) +
                abs(coordinates[corners[i]][1] - coordinates[corners[j]][1])):
            print("Fail!")
            exit(0)

possible_coordinates = []

for corner in corners:
    distance = corner_distances[corner]["2026"]
    if len(possible_coordinates) == 0:
        for direction in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
            for i in range(distance + 1):
                x = coordinates[corner][0] + (i * direction[0])
                y = coordinates[corner][1] + ((distance - i) * direction[1])
                if (x, y) not in possible_coordinates:
                    possible_coordinates.append((x, y))
    else:
        new_possible_coordinates = []
        for direction in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
            for i in range(distance + 1):
                x = coordinates[corner][0] + (i * direction[0])
                y = coordinates[corner][1] + ((distance - i) * direction[1])
                if (x, y) in possible_coordinates:
                    new_possible_coordinates.append((x, y))
        possible_coordinates = new_possible_coordinates

for coordinates in possible_coordinates:
    print(coordinates[0], coordinates[1])
