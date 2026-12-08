# https://coderun.yandex.ru/problem/restore-the-matrix

n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]

used = set()
for row in matrix:
    used.update(row)

missing = [value for value in range(1, n * n + 1) if value not in used]
index = 0

for i in range(n):
    for j in range(n):
        if matrix[i][j] == 0:
            matrix[i][j] = missing[index]
            index += 1

for row in matrix:
    print(*row)
