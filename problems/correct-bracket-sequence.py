# https://coderun.yandex.ru/problem/correct-bracket-sequence

import sys

sequence = sys.stdin.read().strip()

pairs = {')': '(', ']': '[', '}': '{'}
stack = []
correct = True

for char in sequence:
    if char in '([{':
        stack.append(char)
    else:
        if not stack or stack.pop() != pairs[char]:
            correct = False
            break

if stack:
    correct = False

print('yes' if correct else 'no')
