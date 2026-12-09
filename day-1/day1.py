from collections import Counter

data: list[int] = []

with open("data.txt") as f:
    for x in f:
        data.append(int(x))

data = Counter(data)

first1 = data.most_common()[0][0]
second1 = data.most_common()[1][0]
third1 = data.most_common()[2][0]

first2 = data.most_common()[-1][0]
second2 = data.most_common()[-2][0]
third2 = data.most_common()[-3][0]

print(f"Part 1: {first1 * second1 * third1}")
print(f"Part 2: {first2 * second2 * third2}")
