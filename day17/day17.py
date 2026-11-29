import os.path
import os
import sys
from heapq import heapify, heappop, heappush
from hashlib import md5

# remarks:
# - bfs probably better
# - function shortest_path() yields the longest path for part 2 :)

dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa


type Pos = tuple[int, int]  # (y,x) y downwards
type Item = tuple[int, int, Pos, str]  # (prio,steps,pos,path)


def shortest_path(passcode: str, part2: bool = False) -> str:
    DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    pos_start = (0, 0)
    pos_end = (3, 3)
    # no states, how to prune?
    init: Item = (0, 0, pos_start, "")
    q: list[Item] = [init]
    heapify(q)

    longest_path = ""
    k = 0
    while q:
        k += 1
        prio, steps, pos, path = heappop(q)

        if pos == pos_end:
            if part2:
                longest_path = path
                continue
            else:
                print(f"k = {k}")
                return path

        to_hash = passcode + path
        hash_hex = md5(to_hash.encode()).hexdigest()
        door_open = [int(c, 16) > 10 for c in hash_hex[:4]]  # [U,D,L,R]
        for door_is_open, (d, (dy, dx)) in zip(door_open, DIRS.items()):
            if not door_is_open:
                continue

            new_y, new_x = pos[0] + dy, pos[1] + dx
            if not (0 <= new_y < 4) or not (0 <= new_x < 4):
                continue

            new_pos = (new_y, new_x)
            new_steps = steps + 1
            new_prio = new_steps
            new_path = path + d

            heappush(q, (new_prio, new_steps, new_pos, new_path))

    # part 2
    print(f"k = {k}")
    return longest_path


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    PASSCODE = data
    p1 = shortest_path(PASSCODE)
    print("Part 1:", p1)

    p2 = shortest_path(PASSCODE, True)
    print("Part 2:", len(p2))


if __name__ == "__main__":
    main()
