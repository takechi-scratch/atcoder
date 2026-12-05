from collections import deque

N = int(input())
A = [[int(x) for x in input().split()] for _ in range(N)]
min_step = [[10**18] * N for _ in range(N)]
min_step[0][0] = 1

bfs = deque([(0, 0)])

while len(bfs) > 0:
    x, y = bfs.popleft()

    now = min_step[x][y]
    if now % 2 == 0:
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            if not (0 <= x + dx < N and 0 <= y + dy < N):
                continue

            nx, ny = x + dx, y + dy
            if A[nx][ny] > A[x][y] and min_step[nx][ny] > now + 1:
                min_step[nx][ny] = now + 1
                bfs.append((nx, ny))
    else:
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            if not (0 <= x + dx < N and 0 <= y + dy < N):
                continue

            nx, ny = x + dx, y + dy
            if A[nx][ny] < A[x][y] and min_step[nx][ny] > now + 1:
                min_step[nx][ny] = now + 1
                bfs.append((nx, ny))

if min_step[-1][-1] >= 10**18:
    print(-1)
else:
    print(min_step[-1][-1])
