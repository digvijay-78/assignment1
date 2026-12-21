import sys


def solve():
    data = sys.stdin.read().split()
    if not data:
        return

    idx = 0
    W = int(data[idx]); idx += 1
    H = int(data[idx]); idx += 1
    N = int(data[idx]); idx += 1
    K = int(data[idx]); idx += 1

    shadows = []
    for _ in range(K):
        b_id = int(data[idx])
        x = int(data[idx + 1])
        y = int(data[idx + 2])
        w = int(data[idx + 3])
        h = int(data[idx + 4])
        L = int(data[idx + 5])
        R = int(data[idx + 6])
        idx += 7
        shadows.append((x, y, x + w, y + h, L, R))

    QL = int(data[idx]); idx += 1
    QR = int(data[idx]); idx += 1

    max_area = 0

    for t in range(QL, QR + 1):
        grid = [[False] * W for _ in range(H)]
        for x1, y1, x2, y2, L, R in shadows:
            if L <= t <= R:
                for cy in range(y1, y2):
                    row = grid[cy]
                    for cx in range(x1, x2):
                        row[cx] = True

        area = sum(sum(row) for row in grid)
        if area > max_area:
            max_area = area

    print(max_area, end="")


if __name__ == "__main__":
    solve()