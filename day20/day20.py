import os.path
import os
import sys
from collections import deque

dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa


def create_blacklist(data: str) -> list[range]:
    # [a,b) type intervals
    blacklist: list[range] = []
    for line in data.splitlines():
        start, end = map(int, line.split("-"))
        blacklist.append(range(start, end+1))
    return blacklist


def union_intervals(blacklist: list[range]) -> list[range]:
    if len(blacklist) == 1:
        return blacklist

    done: list[range] = []
    q = deque(sorted(blacklist, key=lambda x: (x.start, x.stop)))
    while q:
        if len(q) == 1:
            done.append(q.pop())
            break

        # its sorted: i1.start <= i2.start
        i1, i2 = q.popleft(), q.popleft()
        if i2.start <= i1.stop:
            merged = range(i1.start, max(i1.stop, i2.stop))
            q.appendleft(merged)
        else:  # disjoint
            done.append(i1)
            q.appendleft(i2)
    return done


def lowest_ip(blacklist: list[range]) -> int:
    cand = blacklist[0]
    return cand.start if cand.start != 0 else cand.stop


def number_allowed(blacklist: list[range]) -> int:
    res = 2**32 - sum(len(r) for r in blacklist)
    return res


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    blacklist = create_blacklist(data)
    merged_blacklist = union_intervals(blacklist)

    p1 = lowest_ip(merged_blacklist)
    print("Part 1:", p1)

    p2 = number_allowed(merged_blacklist)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
