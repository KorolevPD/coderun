# https://coderun.yandex.ru/problem/summ-of-the-various

import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
numbers = data[1:1 + n]

print(sum(set(numbers)))
