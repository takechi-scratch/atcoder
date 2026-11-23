from bisect import bisect_right

N = int(input())
C = [int(x) for x in input().split()]

diff_pos = [-(10**18)]
for i in range(1, N):
    if C[i] != C[i - 1]:
        diff_pos.append(i)

diff_pos.append(10**18)

ans = []
for i in range(N):
    index = bisect_right(diff_pos, i)
    left_pos = diff_pos[index - 1] - 1
    right_pos = diff_pos[index]
    ans.append(min(i - left_pos, right_pos - i))

print(*ans)
