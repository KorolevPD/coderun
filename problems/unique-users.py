# https://coderun.yandex.ru/problem/unique-users

import sys

data = sys.stdin.read().split()
n = int(data[0])

users = set()

for address in data[1:1 + n]:
    login, domain = address.split('@')

    login = login.split('-')[0].replace('.', '')
    domain = domain.rsplit('.', 1)[0]

    users.add(login + '@' + domain)

print(len(users))
