A, B = [int(x) for x in input().split()]

for i in range(1, 30):
    if 2 * A * (2**i - 1) >= B * 2**i:
        print(i)
        exit()

print(-1)
