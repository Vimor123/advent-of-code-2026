input_file = open("input.txt")

program = []

for line in input_file:
    program = list(line.strip())

input_file.close()

waypoints = ["r", "o", "y", "g", "b", "v"]

program_waypoint_count = {}

for waypoint in waypoints:
    program_waypoint_count[waypoint] = 0

for waypoint in program:
    program_waypoint_count[waypoint] += 1

optimal_order = list(reversed(waypoints))
optimal_order.insert(0, optimal_order.pop(-1))

distance = 0
current_waypoint = "r"
for waypoint in optimal_order:
    if program_waypoint_count[waypoint] > 0:
        if waypoints.index(current_waypoint) != waypoints.index(waypoint):
            distance += (waypoints.index(waypoint) - waypoints.index(current_waypoint)) % len(waypoints)
        else:
            distance += len(waypoints)
        distance += (program_waypoint_count[waypoint] - 1) * len(waypoints)
        current_waypoint = waypoint

print(distance)
