# https://coderun.yandex.ru/problem/normalization-of-indicators

import sys
from bisect import bisect_left

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
canonical = sorted(data[1:1 + n])
m = data[1 + n]
queries = data[2 + n:2 + n + m]

for value in queries:
    position = bisect_left(canonical, value)

    if position == 0:
        answer = canonical[0]
    elif position == n:
        answer = canonical[-1]
    elif value - canonical[position - 1] < canonical[position] - value:
        answer = canonical[position - 1]
    else:
        answer = canonical[position]

    print(answer)
