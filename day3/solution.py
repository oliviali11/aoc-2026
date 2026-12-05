import sys

forest = sys.stdin.read().strip().splitlines()
n = len(forest)
m = len(forest[0])

def count_squares():
    num_squares = 0

    for i in range(n):
        for j in range(m):
            if forest[i][j] == '#':
                side = min(i, j)
                for k in range(side, 0, -1):
                    r = i-k
                    c = j-k
                    if forest[r][c] == '#' and forest[i][c] == '#' and forest[r][j] == '#':
                        num_squares += 1

    return num_squares

def count_rotated_squares():
    num_squares = 0

    for i in range(n):
        for j in range(m):
            if forest[i][j] == '#':
                for k in range(1, i+1):
                    for l in range(j+1):
                        if k == 0 and l == 0:
                            continue
                        r1 = i-k
                        c1 = j-l
                        r2 = r1+l
                        c2 = c1-k
                        r3 = r2+k
                        c3 = c2+l
                        if check_bounds(r1, c1) and check_bounds(r2, c2) and check_bounds(r3, c3) and \
                        forest[r1][c1] == '#' and forest[r2][c2] == '#' and forest[r3][c3] == '#':
                            num_squares += 1

    return num_squares

def check_bounds(x, y):
    return 0 <= x < n and 0 <= y < m

ans1 = count_squares()
print(ans1)

ans2 = count_rotated_squares()
print(ans2)