# https://coderun.yandex.ru/problem/great-lineland-migration

import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
prices = data[1:1 + n]

answer = [-1] * n
stack = []

for i in range(n - 1, -1, -1):
    while stack and prices[stack[-1]] >= prices[i]:
        stack.pop()

    if stack:
        answer[i] = stack[-1]

    stack.append(i)

print(' '.join(map(str, answer)))
