N = int(input())
Monsters = [[int(x) for x in input().split()] for _ in range(N)]

dp = [10**18] * (N + 10)
dp[0] = 0
for l, p in Monsters[:-1]:
    next_dp = dp[:]
    for x in range(l, len(dp)):
        next_dp[x] = min(dp[x - 1] + p, next_dp[x])

    dp = next_dp

l, p = Monsters[-1]
ans = 10**18
for x in range(l, len(dp)):
    ans = min(ans, dp[x - 1] + p)


if ans == 10**18:
    print(-1)
else:
    print(ans)
