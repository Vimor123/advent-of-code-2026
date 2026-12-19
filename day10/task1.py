input_file = open("input.txt")

areas = [[]]

for line in input_file:
    if line.strip() == "":
        areas.append([])
    else:
        areas[-1].append(list(line.strip()))

input_file.close()


def moves_to_shelter(area, i, j):
    if i not in range(len(area)) or j not in range(len(area[0])):
        return -1
    if area[i][j] == "#":
        return -1
    if area[i][j] == "S":
        return 0

    visited = set()
    start = (i, j)
    q = [(start, 0)]
    visited.add(start)

    while len(q) > 0:
        v, l = q.pop(0)
        for direction in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            new_v = (v[0] + direction[0], v[1] + direction[1])
            if new_v[0] in range(len(area)) and new_v[1] in range(len(area[0])):
                if area[new_v[0]][new_v[1]] == "S":
                    return l + 1
                elif area[new_v[0]][new_v[1]] != "#" and new_v not in visited:
                    q.append((new_v, l + 1))
                    visited.add(new_v)

    return -1

x = 1
for area in areas:
    s = 0
    for i in range(len(area)):
        for j in range(len(area[i])):
            if area[i][j] == "@":
                s += moves_to_shelter(area, i, j)
    x *= s
print(x)
