from collections import defaultdict, deque

N, M = [int(x) for x in input().split()]
sides = [defaultdict(list) for _ in range(N)]
sides_left: list[None | list[list[int]]] = [None] * N
for _ in range(M):
    u, v, c = [int(x) for x in input().split()]
    sides[u - 1][c].append(v - 1)

best_scores = defaultdict(lambda: 10**18)
bfs = deque([(0, -1)])
for c in sides[0].keys():
    best_scores[(0, c)] = 0
best_scores[(0, -1)] = 0

while len(bfs) > 0:
    now, before_c = bfs.popleft()
    now_score = best_scores[(now, before_c)]
    if sides_left[now] is None:
        for next_color, value in sides[now].items():
            if next_color == before_c:
                sides_left[now] = [[next_color], value]
                continue

            for next_node in value:
                if best_scores[(next_node, next_color)] <= now_score + 1:
                    continue

                best_scores[(next_node, next_color)] = now_score + 1
                bfs.append((next_node, next_color))

    elif sides_left[now][0][0] != -1:
        if sides_left[now][0][0] == before_c:
            continue

        next_color = sides_left[now][0][0]
        for next_node in sides_left[now][1]:
            if best_scores[(next_node, next_color)] <= now_score + 1:
                continue

            best_scores[(next_node, next_color)] = now_score + 1
            bfs.append((next_node, next_color))

        sides_left[now][0][0] = -1

ans = 10**18
for key, value in best_scores.items():
    now, color = key
    if now != N - 1:
        continue
    ans = min(ans, value)

if ans == 10**18:
    print(-1)
else:
    print(ans)
