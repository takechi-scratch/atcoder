from bisect import bisect_right

# import sys

# sys.setrecursionlimit(10**7)


def solve(N: int, M: int, sides: list[list[int]], costs: list[list[int]]):
    for i in range(N):
        sc = [(y, x) for x, y in zip(sides[i], costs[i])]
        sc.sort()
        sides[i] = [x[1] for x in sc]
        costs[i] = [x[0] for x in sc]

    now_ans: dict[tuple[int, int], int] = {}
    now_min_ans_cache = [[0] for _ in range(N)]
    costs_max = [max(x) if len(x) > 0 else 0 for x in costs]

    def dfs(now: int, now_cost_max: int):
        # if now == 4 and now_cost_max == 30:
        #     breakpoint()
        if (now, now_cost_max) in now_ans:
            return now_ans[(now, now_cost_max)]

        if costs_max[now] <= now_cost_max:
            ans = 0
            now_ans[(now, now_cost_max)] = ans
            return ans

        cache = now_min_ans_cache[now]
        index = bisect_right(costs[now], now_cost_max)

        if index == len(costs[now]):
            ans = 0
        else:
            i = len(costs[now]) - len(cache)
            while i >= 0 and not (1 <= len(costs[now]) - index < len(now_min_ans_cache[now])):
                next_node, next_cost = sides[now][i], costs[now][i]
                cache.append(max(cache[-1], dfs(next_node, next_cost) + next_cost))

                i -= 1

            ans = cache[len(costs[now]) - index]

        now_ans[(now, now_cost_max)] = ans
        return ans

    for i in range(N):
        dfs(i, -1)

    return max(now_ans.values())


T = int(input())
for _ in range(T):
    N, M = [int(x) for x in input().split()]
    sides = [[] for _ in range(N)]
    costs = [[] for _ in range(N)]
    for _ in range(M):
        u, v, c = [int(x) for x in input().split()]
        u, v = u - 1, v - 1
        sides[u].append(v)
        sides[v].append(u)
        costs[u].append(c)
        costs[v].append(c)

    print(solve(N, M, sides, costs))
