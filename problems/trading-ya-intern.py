# https://coderun.yandex.ru/problem/trading-ya-intern

import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]

sellers = sorted(data[2:2 + n])
buyers = sorted(data[2 + n:2 + n + m])

profit = 0
seller_index = 0

for buyer_index in range(m - 1, -1, -1):
    if seller_index < n and sellers[seller_index] <= buyers[buyer_index]:
        profit += buyers[buyer_index] - sellers[seller_index]
        seller_index += 1
    else:
        break

print(profit)
