# https://coderun.yandex.ru/problem/dec-with-error-protection

import sys
from collections import deque

dec = deque()

for line in sys.stdin:
    parts = line.split()
    if not parts:
        continue

    command = parts[0]

    if command == 'push_front':
        dec.appendleft(int(parts[1]))
        print('ok')
    elif command == 'push_back':
        dec.append(int(parts[1]))
        print('ok')
    elif command == 'pop_front':
        if dec:
            print(dec.popleft())
        else:
            print('error')
    elif command == 'pop_back':
        if dec:
            print(dec.pop())
        else:
            print('error')
    elif command == 'front':
        if dec:
            print(dec[0])
        else:
            print('error')
    elif command == 'back':
        if dec:
            print(dec[-1])
        else:
            print('error')
    elif command == 'size':
        print(len(dec))
    elif command == 'clear':
        dec.clear()
        print('ok')
    elif command == 'exit':
        print('bye')
        break
