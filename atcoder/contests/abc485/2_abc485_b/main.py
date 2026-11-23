N, M = [int(x) for x in input().split()]
S = [input() for _ in range(N)]

for i in range(N):
    if S[i] == "x" * M:
        print("Faucet", i + 1)
        exit()

for j in range(M):
    if all(S[x][j] == "x" for x in range(N)):
        print("Drain", j + 1)
        exit()
