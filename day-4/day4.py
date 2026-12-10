data = []

with open("data.txt") as f:
    for line in f:
        cleaned_line = line.strip()
        if cleaned_line:
            data.append(cleaned_line)

def valid_cicle(code: str, l: int) -> bool:
    for start in range(l):
        color = None
        for i in range(start, len(code), l):
            character = code[i]

            if character != '?':
                if color is None:
                    color = character
                elif character != color:
                    return False
    return True

def calculate_instructions(list_codes: list[str]) -> int:
    total = 0

    for code in list_codes:
        for L in range(1, len(code) + 1):
            if valid_cicle(code, L):
                total += L
                break
    return total

print(f"Part 1: {calculate_instructions(data)}")
giant_barcode = "".join(data)
print(f"Part 2: {calculate_instructions([giant_barcode])}")
