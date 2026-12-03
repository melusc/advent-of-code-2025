import re
from pathlib import Path

input = Path(__file__).parent / "input"
input = input.read_text().strip()

re_invalid_id = re.compile(r"^(\d+)\1$")
re_invalid_id2 = re.compile(r"^(\d+)\1+$")

invalid_sum = 0
invalid_sum2 = 0
for entry in input.split(","):
    left, right = entry.split("-")
    low = int(left.strip())
    high = int(right.strip())

    for i in range(low, high + 1):
        id = str(i)

        if re_invalid_id.match(id):
            invalid_sum += i

        if re_invalid_id2.match(id):
            invalid_sum2 += i


print("1:", invalid_sum)
print("2:", invalid_sum2)
