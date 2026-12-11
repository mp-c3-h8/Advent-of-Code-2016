import os.path
import os
import sys
import re

dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa

type Pos = complex  # x+j*y, y downwards
type Node = tuple[int, int, int]  # size,used,avail
type Grid = dict[Pos, Node]


def create_grid(data: str) -> Grid:
    grid = {}
    for line in data.splitlines()[2:]:
        x, y, size, used, avail, use = map(int, re.findall(r"\d+", line))
        grid[x+1j*y] = (size, used, avail)
    return grid


def num_viable_pairs(grid: Grid) -> int:
    res = 0
    for n1 in grid.values():
        for n2 in grid.values():
            if n1 == n2 or n1[1] == 0 or n2[2]-n1[1] < 0:
                continue
            res += 1
    return res


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    grid = create_grid(data)

    p1 = num_viable_pairs(grid)
    print("Part 1:", p1)

    p2 = 0
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
