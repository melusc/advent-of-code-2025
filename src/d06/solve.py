from pathlib import Path

import numpy as np

input = Path(__file__).parent / "input"

numbers_list: list[list[int]] = []
instructions: list[str]

number_rows_raw: list[list[str]] = []

w = -1

with input.open() as f:
    for line in f:
        line = line.strip("\n").strip("\r")
        if w == -1:
            w = len(line)

        assert w == len(line)

        parts = [part for part in line.split()]

        if parts[0].isnumeric():
            numbers_list.append([int(part) for part in parts])
            number_rows_raw.append(list(line))
        else:
            instructions = parts

numbers = np.matrix(numbers_list, dtype=np.uint64)
sum = 0

for i, c in enumerate(instructions):
    if c == "+":
        sum += np.sum(numbers[:, i])
    else:
        sum += np.prod(numbers[:, i])

print("1:", sum)

number_rows_raw_np = np.matrix(number_rows_raw)

sum2 = 0

acc: list[int] = []
x = 0
op_i = 0

while x < w:
    col = number_rows_raw_np[:, x]
    col = "".join(c[0, 0] for c in col)
    if col.strip() == "":
        if instructions[op_i] == "+":
            sum2 += np.sum(acc)
        else:
            sum2 += np.prod(acc)

        op_i += 1
        x += 1
        acc = []
        continue

    acc.append(int(col))
    x += 1

if acc:
    if instructions[op_i] == "+":
        sum2 += np.sum(acc)
    else:
        sum2 += np.prod(acc)

print("2:", sum2)
