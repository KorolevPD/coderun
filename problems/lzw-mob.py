# https://coderun.yandex.ru/problem/lzw-mob

text = input().strip()

root = {}
first = text[0]
root[first] = {'$': True}

blocks = [first]
i = 1

while i < len(text):
    node = root
    j = i
    best = i

    while j < len(text) and text[j] in node:
        node = node[text[j]]
        j += 1
        if '$' in node:
            best = j

    if best == len(text):
        blocks.append(text[i:best])
        break

    new_block = text[i:best + 1]
    blocks.append(new_block)

    node = root
    for char in new_block:
        if char not in node:
            node[char] = {}
        node = node[char]
    node['$'] = True

    i = best + 1

print(' '.join(blocks))
