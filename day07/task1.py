input_file = open("input.txt")

instructions = []

for line in input_file:
    instructions.append(line.strip())

input_file.close()

coordinates = {}

def find_coordinates(item):
    if item not in coordinates:
        for instruction in instructions:
            instruction_segments = instruction.split()
            instruction_item = instruction_segments[0]
            if instruction_item == item:
                if "is at" in instruction:
                    item_coordinates = instruction_segments[3].split(",")
                    coordinates[item] = (float(item_coordinates[0]),
                                         float(item_coordinates[1]))
                    return coordinates[item]

                elif "from" in instruction:
                    prev_item = instruction_segments[4]
                    move = instruction_segments[2].split(",")
                    prev_item_coordinates = find_coordinates(prev_item)
                    coordinates[item] = (prev_item_coordinates[0] + float(move[0]),
                                         prev_item_coordinates[1] + float(move[1]))
                    return coordinates[item]

                elif "between" in instruction:
                    item1_coords = find_coordinates(instruction_segments[3])
                    item2_coords = find_coordinates(instruction_segments[5])
                    coordinates[item] = ((item1_coords[0] + item2_coords[0]) / 2,
                                         (item1_coords[1] + item2_coords[1]) / 2)
                    return coordinates[item]

                else:
                    print("Unknown instruction")
                    exit(0)

        print("Item {} not found in instructions".format(item))
        exit(0)

    return coordinates[item]

coords = find_coordinates("SHOVEL")
print("{},{}".format(int(coords[0]), int(coords[1])))
