N, Q = [int(x) for x in input().split()]
K = [int(x) for x in input().split()]

now = list(range(1, N + 1))
for x in K:
    now[:x] = [-now[i] for i in range(x - 1, -1, -1)]

print(*now, sep="\n")
