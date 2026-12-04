# This file is part of advent-of-code-2025. It contains solutions
# to adventofcode.com's 2025 problems.
# Copyright (C) 2026, Luca Schnellmann <oss@lusc.ch>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.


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
