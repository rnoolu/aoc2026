from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
lines = input_path.read_text().splitlines()

lines.sort()

print(lines)

counts = {}
for number in lines:
	if number in counts:
		counts[number] += 1
	else:
		counts[number] = 1

counts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))

print(counts)

print(list(counts.items())[0][0])
print(list(counts.items())[1][0])
print(list(counts.items())[2][0])

print("Day 1 Part 1: ", int(list(counts.items())[0][0]) * int(list(counts.items())[1][0]) * int(list(counts.items())[2][0]))

counts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=False))

print(counts)

print(list(counts.items())[0][0])
print(list(counts.items())[1][0])
print(list(counts.items())[2][0])

print("Day 1 Part 2: ", int(list(counts.items())[0][0]) * int(list(counts.items())[1][0]) * int(list(counts.items())[2][0]))