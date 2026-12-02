# https://coderun.yandex.ru/problem/drunkard-game

import sys
from collections import deque

data = list(map(int, sys.stdin.buffer.read().split()))
first = deque(data[:5])
second = deque(data[5:10])

moves = 0

while first and second and moves < 1_000_000:
    first_card = first.popleft()
    second_card = second.popleft()

    first_wins = ((first_card == 0 and second_card == 9)
                  or (first_card > second_card
                      and not (first_card == 9 and second_card == 0)))

    if first_wins:
        first.append(first_card)
        first.append(second_card)
    else:
        second.append(first_card)
        second.append(second_card)

    moves += 1

if not first:
    print('second', moves)
elif not second:
    print('first', moves)
else:
    print('botva')
