from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
lines = input_path.read_text().splitlines()

q1_lines = [line.strip("?") or "r" for line in lines]

def find_total_instr(lines):
    if isinstance(lines, str):
        lines = [lines]

    tot_instr = 0
    for line in lines:
        for instr_len in range (1, len(line) + 1):
            rep = int(len(line)/instr_len) + 1
            instr = line[0:instr_len]
            question_count = 0
            instr_parts = []
            for char in instr:
                if char == "?":
                    question_count += 1
                    marker = str(question_count) if question_count <= 9 else chr(0xE000 + question_count)
                    instr_parts.append(marker)
                else:
                    instr_parts.append(char)
            instr = "".join(instr_parts)
            new_line = instr * rep
            new_line = new_line[0:len(line)]
            #print(f"line: {line}, instr_len: {instr_len}, instr: {instr}, new_line: {new_line}")

            for index, (candidate_char, original_char) in enumerate(zip(new_line, line)):
                if (candidate_char.isdigit() or 0xE000 < ord(candidate_char) <= 0xF8FF) and original_char != "?":
                    new_line = new_line.replace(candidate_char, original_char)

            #print(f"                                         new_line: {new_line}")

            if all(a == b or b == "?" for a, b in zip(new_line, line)):
                #print(f"Found match for line: {line}, instr_len: {instr_len}")
                break
        tot_instr += instr_len
    return tot_instr

tot_instr = find_total_instr(q1_lines)
print("==================================")
print("Day 4 Part 1: ", tot_instr)
print("==================================")

lines = "".join(lines)
#print(lines)

tot_instr = find_total_instr(lines)
print("==================================")
print("Day 4 Part 2: ", tot_instr)
print("==================================")