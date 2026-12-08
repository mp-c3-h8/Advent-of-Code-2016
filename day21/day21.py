import os.path
import os
import sys

dir_path = os.path.dirname(os.path.realpath(__file__))
sys.path.append(os.path.join(dir_path, '..', 'utils'))
from utils import timed  # noqa


def create_password(data: str) -> str:
    pwd = "abcdefgh"
    q = list(pwd)
    for line in data.splitlines():
        match line.split():
            case "swap", "position", x, _, _, y:
                x, y = int(x), int(y)
                q[x], q[y] = q[y], q[x]
            case "swap", "letter", a, _, _, b:
                x, y = q.index(a), q.index(b)
                q[x], q[y] = q[y], q[x]
            case "rotate", d, x, _:
                x = int(x) % len(pwd)
                k = 1 if d == "right" else -1
                q = q[-k*x:] + q[:-k*x]
            case "rotate", "based", _, _, _, _, a:
                x = q.index(a)
                x = x+2 if x >= 4 else x+1
                x %= len(pwd)
                q = q[-x:] + q[:-x]
            case "reverse", _, x, _, y:
                x, y = int(x), int(y)
                q[x:y+1] = q[x:y+1][::-1]
            case "move", _, x, _, _, y:
                x, y = int(x), int(y)
                a = q.pop(x)
                q.insert(y, a)

    return "".join(q)


@timed("All")
def main() -> None:
    input_path = os.path.join(dir_path, "input.txt")
    with open(input_path) as f:
        data = f.read()

    p1 = create_password(data)
    print("Part 1:", p1)

    p2 = 0
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
