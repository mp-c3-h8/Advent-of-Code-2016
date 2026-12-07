import os.path
import os
import sys

dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa


def who_gets_the_presents(num_elves: int) -> int:
    n = num_elves
    first, last = 1, n
    history = []

    while n > 2:
        div, mod = divmod(n, 2)
        n -= div
        if mod == 0:
            first = first
            last = (last-1 - sum(history)) % (num_elves+1)
            history.append(1)
        else:
            first = last
            last = (last-2 - sum(history)) % (num_elves+1)
            history.append(2)
        print(f"n={n}: ", first, last)

    return 0


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    print("t:", -3 % 10)
    num_elves = int(data)
    p1 = who_gets_the_presents(7)
    print("Part 1:", p1)

    p2 = 0
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
