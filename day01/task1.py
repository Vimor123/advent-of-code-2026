input_file = open("input.txt")

id_counts = {}

for line in input_file:
    id = int(line.strip())
    if id in id_counts:
        id_counts[id] += 1
    else:
        id_counts[id] = 1

input_file.close()

id_count_list = []

for id, count in id_counts.items():
    id_count_list.append((id, count))

def sort_ids(id_tuple):
    return id_tuple[1]

id_count_list.sort(key = sort_ids, reverse = True)

x = 1
for id_count in id_count_list[:3]:
    x *= id_count[0]
print(x)
