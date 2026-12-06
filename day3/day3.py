from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
with input_path.open("r") as file:
    grid = [list(line.strip()) for line in file if line.strip()] 

print("rows:", len(grid))
print("columns:", len(grid[0]))

def find_square(grid, row, col, size):
    if row >= len(grid) or col >= len(grid[0]):
        return 0
    if(row + size >= len(grid) or col + size >= len(grid[0])):
        return 0
    if grid[row][col] == "#" and grid[row+size][col] == "#" and grid[row][col+size] == "#" and grid[row+size][col+size] == "#":
        return 1
    return 0

count = 0
for row in range(len(grid)):
    for col in range(len(grid[0])):
        for size in range(1, len(grid)):
            count += find_square(grid, row, col, size)

print(f"Day 3 Part 1: {count}")

def find_any_square(grid, row, col, size):
    num = 0
    if row >= len(grid) or col >= len(grid[0]):
        return 0
    if(row + size >= len(grid) or col + size >= len(grid[0])):
        return 0
    for rot in range(size):
        if grid[row][col+rot] == "#" and grid[row+size-rot][col] == "#" and grid[row+rot][col+size] == "#" and grid[row+size][col+size-rot] == "#":
            num += 1
    return num

count = 0
for row in range(len(grid)):
    for col in range(len(grid[0])):
        for size in range(1, len(grid)):
            count += find_any_square(grid, row, col, size)

print(f"Day 3 Part 2: {count}")