# https://coderun.yandex.ru/problem/grasshopper

n, k = map(int, input().split())

dp = [0] * (n + 1)
dp[1] = 1

for i in range(2, n + 1):
    for jump in range(1, k + 1):
        if i - jump >= 1:
            dp[i] += dp[i - jump]

print(dp[n])
