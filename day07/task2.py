import z3

input_file = open("input.txt")

instructions = []

for line in input_file:
    instructions.append(line.strip())

input_file.close()

s = z3.Solver()
P = lambda S: z3.Reals(f"{S}_x {S}_y")
for instruction in instructions:
    match instruction.split():
        case [a, "is", "at", xy]:
            s.add(*(p == int(v) for p, v in zip(P(a), xy.split(","))))
        case [a, "is", d, "from", b]:
            s.add(*(p == q + int(v) for p, q, v in zip(P(a), P(b), d.split(","))))
        case [a, "is", "between", b, "and", c]:
            s.add(*(2 * p == q + r for p, q, r in zip(P(a), P(b), P(c))))
        case _:
            assert False

assert s.check() == z3.sat
m = s.model()

x, y = (m[v].as_long() for v in P("X"))

print("{},{}".format(x,y))

# Credits: https://github.com/hughcoleman
