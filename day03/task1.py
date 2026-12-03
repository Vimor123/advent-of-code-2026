input_file = open("input.txt")

trees_on_map = {}

tree_row = 0

for line in input_file:
    row = list(line.strip())
    trees_on_map[tree_row] = []
    for column in range(len(row)):
        if row[column] == "#":
            trees_on_map[tree_row].append(column)
    tree_row += 1

input_file.close()

square_count = 0

for i in range(len(trees_on_map)):
    for j in range(len(trees_on_map[i]) - 1):
        possible_left_corner = (i, trees_on_map[i][j])
        for k in range(j + 1, len(trees_on_map[i])):
            possible_right_corner = (i, trees_on_map[i][k])
            diff = possible_right_corner[1] - possible_left_corner[1]
            if i + diff in trees_on_map:
                if (possible_left_corner[1] in trees_on_map[i + diff] and
                        possible_right_corner[1] in trees_on_map[i + diff]):
                    square_count += 1

print(square_count)
