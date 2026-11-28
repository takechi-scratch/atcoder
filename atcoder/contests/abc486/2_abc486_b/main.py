N, M = [int(x) for x in input().split()]
A = [int(x) for x in input().split()]

for _ in range(M):
    x, y = [int(x) for x in input().split()]
    A.remove(x)
    A.append(y)

A.sort()
print(*A)
