input_file = open("input.txt")

mainboard = []

for line in input_file:
    mainboard.append(list(line.strip()))
    pass

input_file.close()

mainboard_rows = len(mainboard)
mainboard_cols = len(mainboard[0])

piece_directions = {
    "|" : [(-1, 0), (1, 0)],
    "-" : [(0, 1), (0, -1)],
    "F" : [(1, 0), (0, 1)],
    "7" : [(1, 0), (0, -1)],
    "L" : [(-1, 0), (0, 1)],
    "J" : [(-1, 0), (0, -1)]
}

def deduce_trace(i, j):
    status = 0

    if i not in range(mainboard_rows) or j not in range(mainboard_cols):
        return status

    if mainboard[i][j] != ".":
        return status

    sides = {}
    for direction in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
        new_i = i + direction[0]
        new_j = j + direction[1]

        if new_i not in range(mainboard_rows) or new_j not in range(mainboard_cols):
            sides[direction] = 0
            continue

        if mainboard[new_i][new_j] == ".":
            sides[direction] = 2
        elif mainboard[new_i][new_j] == "#":
            sides[direction] = 0
        else:
            wall = True
            for piece_direction in piece_directions[mainboard[new_i][new_j]]:
                if (-piece_direction[0], -piece_direction[1]) == direction:
                    wall = False
            if wall:
                sides[direction] = 0
            else:
                sides[direction] = 1

    if list(sides.values()).count(0) == 2:
        status = 1
        walls = []
        for side, side_status in sides.items():
            if side_status == 0:
                walls.append(side)
        for piece, piece_direction_list in piece_directions.items():
            if walls[0] not in piece_direction_list and walls[1] not in piece_direction_list:
                mainboard[i][j] = piece
                break
    elif list(sides.values()).count(1) == 2:
        status = 1
        traces = []
        for side, side_status in sides.items():
            if side_status == 1:
                traces.append(side)
        for piece, piece_direction_list in piece_directions.items():
            if traces[0] in piece_direction_list and traces[1] in piece_direction_list:
                mainboard[i][j] = piece
                break

    return status


additions = []

for i in range(mainboard_rows):
    for j in range(mainboard_cols):
        if deduce_trace(i, j):
            additions.append((i, j))

while len(additions) > 0:
    new_additions = []
    candidates = []
    for addition in additions:
        for direction in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            new_candidate = (addition[0] + direction[0], addition[1] + direction[1])
            if new_candidate not in candidates:
                candidates.append(new_candidate)
    for candidate in candidates:
        if deduce_trace(candidate[0], candidate[1]):
            new_additions.append(candidate)
    additions = new_additions


piece_prices = {
    "|" : 2,
    "-" : 3,
    "F" : 5,
    "7" : 7,
    "L" : 11,
    "J" : 13
}

price = 0
for i in range(mainboard_rows):
    for j in range(mainboard_cols):
        if mainboard[i][j] in piece_prices:
            price += piece_prices[mainboard[i][j]] * (1 + i + 1000 * j)
print(price)
