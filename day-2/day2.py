sequence = "roygbv"

def calculate_distance(current, color):
    return (sequence.find(color) - sequence.find(current)) % len(sequence) or len(sequence)

f = open("data.txt")
data: list[str] = []

for x in f:
    for i in x:
        if (i != '\n'):
            data.append(i)

current = sequence[0]
res1 = 0
for color in data:
    res1 += calculate_distance(current, color)
    current = color

order = sequence[0] + sequence[:0:-1]
priority = {item: i for i, item in enumerate(order)}
data.sort(key = lambda x : priority[x])
print(data)
current = sequence[0]
res2 = 0
for color in data:
    res2 += calculate_distance(current, color)
    current = color

print(f"Part 1: {res1}")
print(f"Part 2: {res2}")
