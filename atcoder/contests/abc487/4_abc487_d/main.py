def solve():
    N, M = [int(x) for x in input().split()]
    S: list[tuple[int, int]] = []
    for _ in range(N):
        k = [int(x) for x in input().split()]
        if len(k) >= 2:
            x = k[0]
            y = k[1]
            S.append((x, y))
    T: set[tuple[int, int]] = set()
    for _ in range(M):
        k = [int(x) for x in input().split()]
        if len(k) >= 2:
            x = k[0]
            y = k[1]
            T.add((x, y))

    # S = [tuple(int(x) for x in input().split()) for _ in range(N)]
    # T = set(tuple(int(x) for x in input().split()) for _ in range(M))

    S_min_x, S_max_x, S_min_y, S_max_y = 10**18, -(10**18), 10**18, -(10**18)
    T_min_x, T_max_x, T_min_y, T_max_y = 10**18, -(10**18), 10**18, -(10**18)

    for x, y in S:
        S_min_x = min(S_min_x, x)
        S_max_x = max(S_max_x, x)
        S_min_y = min(S_min_y, y)
        S_max_y = max(S_max_y, y)

    for x, y in T:
        T_min_x = min(T_min_x, x)
        T_max_x = max(T_max_x, x)
        T_min_y = min(T_min_y, y)
        T_max_y = max(T_max_y, y)

    Sw = S_max_x - S_min_x + 1
    Sh = S_max_y - S_min_y + 1
    Tw = T_max_x - T_min_x + 1
    Th = T_max_y - T_min_y + 1

    if Sw > Tw or Sh > Th:
        print(-1)
        return

    K = [
        (T_min_x - S_min_x, T_min_y - S_min_y),
        (T_min_x - S_min_x, T_max_y - S_max_y),
        (T_max_x - S_max_x, T_min_y - S_min_y),
        (T_max_x - S_max_x, T_max_y - S_max_y),
    ]

    for i in range(4):
        k1x, k1y = K[i]
        for j in range(4):
            k2x, k2y = K[j]

            appeared_T = set()
            ok = True
            for x, y in S:
                pos = (x + k1x, y + k1y)
                if pos not in T:
                    ok = False
                    break

                appeared_T.add(pos)

                pos = (x + k2x, y + k2y)
                if pos not in T:
                    ok = False
                    break

                appeared_T.add(pos)

            if ok and len(appeared_T) == M:
                print(2)
                print(k1x, k1y)
                print(k2x, k2y)
                return

    print(-1)
    # codonで


solve()
