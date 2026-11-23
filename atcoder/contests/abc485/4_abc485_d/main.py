N = int(input())
S = list(input())

first_appear_index = [0] * N

A_index = 10**18
for i in range(N - 1, -1, -1):
    if S[i] == "A":
        A_index = i
    first_appear_index[i] = max(first_appear_index[i], A_index)

A_index = 10**18
for i in range(N - 1, -1, -1):
    if S[i] == "B":
        A_index = i
    first_appear_index[i] = max(first_appear_index[i], A_index)

A_index = 10**18
for i in range(N - 1, -1, -1):
    if S[i] == "C":
        A_index = i
    first_appear_index[i] = max(first_appear_index[i], A_index)

ans = 0
third_start_last = min(i for i in range(N) if first_appear_index[i] == 10**18) - 1
for second_start in range(first_appear_index[0] + 1, N):
    ans += max(third_start_last - first_appear_index[second_start], 0)

print(ans)
