# https://coderun.yandex.ru/problem/game

import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m, k = data[0], data[1], data[2]

grid = []
index = 3

for _ in range(n):
    grid.append(data[index:index + m])
    index += m

changes = [[0] * m for _ in range(n)]
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

for _ in range(k):
    new_grid = [[1] * m for _ in range(n)]

    for i in range(n):
        for j in range(m):
            stable_count = 0
            active_count = 0

            for di, dj in directions:
                ni = i + di
                nj = j + dj

                if 0 <= ni < n and 0 <= nj < m:
                    if grid[ni][nj] == 2:
                        stable_count += 1
                    if grid[ni][nj] != 1:
                        active_count += 1

            if stable_count > 1:
                new_state = 2
            elif active_count > 0:
                new_state = 3
            else:
                new_state = 1

            new_grid[i][j] = new_state

            if new_state != grid[i][j]:
                changes[i][j] += 1

    grid = new_grid

for row in changes:
    print(*row)
