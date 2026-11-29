import os.path
import os
import sys
from itertools import batched


# remarks
# - fast enough to not do any optimization
# - use bits and bit operations
# - convert bits to decimal to save memory


dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa


def calc_checksum(initial: str, length: int) -> str:
    data = initial
    trans = str.maketrans("01", "10")
    while len(data) < length:
        b = data[::-1]
        b = b.translate(trans)
        data += "0" + b
    data = data[:length]

    checksum = "".join("1" if l == r else "0" for l, r in batched(data, 2))
    while len(checksum) % 2 == 0:
        checksum = "".join("1" if l == r else "0" for l, r in batched(checksum, 2))

    return checksum


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    INITIAL = data
    LENGTH = 272
    LENGTH2 = 35651584

    p1 = calc_checksum(INITIAL, LENGTH)
    print("Part 1:", p1)

    p2 = calc_checksum(INITIAL, LENGTH2)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
