import os.path
import os
import sys

# remarks:
# - bitwise XOR etc would be way faster
# - https://en.wikipedia.org/wiki/Rule_90

dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa


def safe_tiles(first_row: str, num_rows: int) -> int:
    # 0 = trap, 1 = safe
    row = [1 if c == "." else 0 for c in first_row]
    num_safe_tiles = sum(row)

    for _ in range(num_rows-1):
        row = [1] + row + [1]
        new_row = []
        for l, c, r in zip(row, row[1:], row[2:]):
            # if (l,c,r) in ((0, 0, 1), (1, 0, 0), (0, 1, 1), (1, 1, 0)):
            # use symmetry to simplify:
            if (l == c and c != r) or (c == r and l != c):
                new_row.append(0)
            else:
                new_row.append(1)
        row = new_row
        num_safe_tiles += sum(row)

    return num_safe_tiles


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    p1 = safe_tiles(data, 40)
    print("Part 1:", p1)

    p2 = safe_tiles(data, 400_000)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
