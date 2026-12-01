# https://coderun.yandex.ru/problem/queue-with-error-protection

import sys
from collections import deque

queue = deque()

for line in sys.stdin:
    parts = line.split()
    if not parts:
        continue

    command = parts[0]

    if command == 'push':
        queue.append(int(parts[1]))
        print('ok')
    elif command == 'pop':
        if queue:
            print(queue.popleft())
        else:
            print('error')
    elif command == 'front':
        if queue:
            print(queue[0])
        else:
            print('error')
    elif command == 'size':
        print(len(queue))
    elif command == 'clear':
        queue.clear()
        print('ok')
    elif command == 'exit':
        print('bye')
        break
