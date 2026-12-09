matrix = []

with open("data.txt") as f:
    for line in f:
        matrix.append(list(line.strip()))

def store_coordinates(matrix: list[list[str]]) -> set[tuple[int, int]]:
    coordinates = set()
    for r, line in enumerate(matrix):
        for c, char in enumerate(line):
            if char == '#':
                coordinates.add((r, c))

    return coordinates

def count_squares(coordinates: set[tuple[int, int]]) -> int:
    count = 0

    for r, c in coordinates:
        for r2, c2 in coordinates:
            if r2 == r and c2 > c:
                d = c2 - c

                if (r + d, c) in coordinates and (r + d, c + d) in coordinates:
                    count += 1

    return count

def count_rotated_squares(coordinates: set[tuple[int, int]]) -> int:
    count = 0

    for r1, c1 in coordinates:
        for r2, c2 in coordinates:
            dr = r2 - r1
            dc = c2 - c1

            if dr >= 0 and dc > 0:
                c_corner = (r2 + dc, c2 - dr)
                d_corner = (r1 + dc, c1 - dr)

                if c_corner in coordinates and d_corner in coordinates:
                    count += 1

    return count

coordinates = store_coordinates(matrix)
p1 = count_squares(coordinates)
p2 = count_rotated_squares(coordinates)

print(f"Part 1: {p1}")
print(f"Part 2: {p2}")
