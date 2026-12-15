# https://coderun.yandex.ru/problem/dayofweek-ya-intern

import sys
from datetime import date

months = {
    'January': 1,
    'February': 2,
    'March': 3,
    'April': 4,
    'May': 5,
    'June': 6,
    'July': 7,
    'August': 8,
    'September': 9,
    'October': 10,
    'November': 11,
    'December': 12,
}

for line in sys.stdin:
    parts = line.split()
    if not parts:
        continue

    day = int(parts[0])
    month = months[parts[1]]
    year = int(parts[2])

    print(date(year, month, day).strftime('%A'))
