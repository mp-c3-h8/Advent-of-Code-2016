import os.path
import os
import sys

dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa


def scramble(data: str, string: str) -> str:
    q = list(string)
    for line in data.splitlines():
        match line.split():
            case "swap", "position", x, *_, y:
                x, y = int(x), int(y)
                q[x], q[y] = q[y], q[x]
            case "swap", "letter", a, *_, b:
                x, y = q.index(a), q.index(b)
                q[x], q[y] = q[y], q[x]
            case "rotate", d, x, _:
                x = int(x) % len(string)
                k = 1 if d == "right" else -1
                q = q[-k*x:] + q[:-k*x]
            case "rotate", "based", *_, a:
                x = q.index(a)
                x = x+2 if x >= 4 else x+1
                x %= len(string)
                q = q[-x:] + q[:-x]
            case "reverse", _, x, _, y:
                x, y = int(x), int(y)
                q[x:y+1] = q[x:y+1][::-1]
            case "move", _, x, *_, y:
                x, y = int(x), int(y)
                a = q.pop(x)
                q.insert(y, a)
    return "".join(q)


def unscramble(data: str, string: str) -> str:
    q = list(string)
    for line in data.splitlines()[::-1]:
        match line.split():
            case "swap", "position", x, *_, y:
                x, y = int(x), int(y)
                q[x], q[y] = q[y], q[x]
            case "swap", "letter", a, *_, b:
                x, y = q.index(a), q.index(b)
                q[x], q[y] = q[y], q[x]
            case "rotate", d, x, _:
                x = int(x) % len(string)
                k = 1 if d == "right" else -1
                q = q[k*x:] + q[:k*x]
            case "rotate", "based", *_, a:
                x = q.index(a)
                old_idx = ((x-1) // 2) % len(string)
                test_x = (x-old_idx) % len(string)
                test = q[test_x:] + q[:test_x]
                if test.index(a) < 4:
                    x = test_x
                else:
                    old_idx = ((x-2) // 2) % len(string)
                    x = (x-old_idx) % len(string)
                q = q[x:] + q[:x]
            case "reverse", _, x, _, y:
                x, y = int(x), int(y)
                q[x:y+1] = q[x:y+1][::-1]
            case "move", _, x, *_, y:
                x, y = int(x), int(y)
                a = q.pop(y)
                q.insert(x, a)
    return "".join(q)


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    p1 = scramble(data, "abcdefgh")
    print("Part 1:", p1)

    p2 = unscramble(data, p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
