import os.path
import os
import sys
import re

dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa


# https://www.geeksforgeeks.org/dsa/chinese-remainder-theorem-in-python/
def gcd_extended(a: int, b: int):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = gcd_extended(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y


# https://www.geeksforgeeks.org/dsa/chinese-remainder-theorem-in-python/
def find_min_x(mods: list[int], rems: list[int]):
    prod = 1
    for n in mods:
        prod *= n

    result = 0
    for i in range(len(mods)):
        prod_i = prod // mods[i]
        _, inv_i, _ = gcd_extended(prod_i, mods[i])
        result += rems[i] * prod_i * inv_i

    return result % prod


def solve(data: str, part2: bool = False) -> int:
    mods, rems = [], []
    for line in data.splitlines():
        i, p, _, s = map(int, re.findall(r"\d+", line))
        mods.append(p)
        rems.append(-s-i)
    if part2:
        mods.append(11)
        rems.append(-0-len(rems)-1)

    return find_min_x(mods, rems)


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    p1 = solve(data)
    print("Part 1:", p1)

    p2 = solve(data, True)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
