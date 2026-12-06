from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
with input_path.open("r") as file:
    input_array = list(file.read().strip())

#print(input_array)

col = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def calc_dist(col, cur_pos, next_pos):
    if (col[cur_pos] < col[next_pos]):
        dist = col[next_pos] - col[cur_pos]
    else:
        dist = col[next_pos] - col[cur_pos] + 6
    return dist

cur_pos = "r"
dist = 0

for item in input_array:
    next_pos = item.strip()
    dist = dist + calc_dist(col, cur_pos, next_pos)
    cur_pos = next_pos

print("Day 2 Part 1: ", dist)

# r -> v -> b -> g -> y -> o
input_array.sort()
#print(input_array)
print("Size: ", len(input_array))

dist = len(input_array) * 6 - 5

print("Day 2 Part 2: ", dist)