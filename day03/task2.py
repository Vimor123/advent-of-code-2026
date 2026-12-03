input_file = open("input.txt")

trees_on_map = []

tree_row = 0

for line in input_file:
    row = list(line.strip())
    for column in range(len(row)):
        if row[column] == "#":
            trees_on_map.append((tree_row, column))
    tree_row += 1

input_file.close()

squares = set()

for tree1_index in range(len(trees_on_map) - 1):
    for tree2_index in range(tree1_index + 1, len(trees_on_map)):
        tree1 = trees_on_map[tree1_index]
        tree2 = trees_on_map[tree2_index]
        diff = (tree2[0] - tree1[0], tree2[1] - tree1[1])
        possible_tree3 = (tree2[0] + diff[1], tree2[1] - diff[0])
        possible_tree4 = (possible_tree3[0] - diff[0], possible_tree3[1] - diff[1])
        if possible_tree3 in trees_on_map and possible_tree4 in trees_on_map:
            square_list = [tree1, tree2, possible_tree3, possible_tree4]
            square_list.sort()
            squares.add(tuple(square_list))

print(len(squares))
