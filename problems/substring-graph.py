# https://coderun.yandex.ru/problem/substring-graph

import sys

data = sys.stdin.buffer.read().split()
t = int(data[0])

index_of = {}
vertices = []
edges = {}

BASE = 20_000

for word_index in range(1, t + 1):
    word = data[word_index].decode()

    ids = []
    for i in range(len(word) - 2):
        triple = word[i:i + 3]
        if triple not in index_of:
            index_of[triple] = len(vertices)
            vertices.append(triple)
        ids.append(index_of[triple])

    for i in range(len(ids) - 1):
        key = ids[i] * BASE + ids[i + 1]
        edges[key] = edges.get(key, 0) + 1

print(len(vertices))
print(len(edges))

for key, weight in edges.items():
    start = key // BASE
    end = key % BASE
    print(vertices[start], vertices[end], weight)
