input_file = open("input.txt")

program = []

for line in input_file:
    program = list(line.strip())

input_file.close()

waypoints = ["r", "o", "y", "g", "b", "v"]

distance = 0
current_waypoint = "r"
for next_waypoint in program:
    if waypoints.index(current_waypoint) != waypoints.index(next_waypoint):
        distance += (waypoints.index(next_waypoint) - waypoints.index(current_waypoint)) % len(waypoints)
    else:
        distance += len(waypoints)
    current_waypoint = next_waypoint

print(distance)
