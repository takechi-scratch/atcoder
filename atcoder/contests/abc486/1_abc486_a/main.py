N = int(input())
S = input()

print(*[{"A": "Alpha", "B": "Bravo", "C": "Charlie"}[x] for x in S])
