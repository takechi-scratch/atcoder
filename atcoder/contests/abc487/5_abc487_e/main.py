# Codon動作確認済み

from math import lcm


def N(x: int):
    MOD = 998244353

    return (pow(10, x, MOD) - 1) % MOD


def solve():
    A, B, K = [int(x) for x in input().split()]
    if A == B:
        print(-1)
        return

    A_appeared = set([0])
    now = 9

    A_cycle = -1
    for i in range(1, A + 100):
        if now in A_appeared:
            if now == 0:
                A_cycle = i
            break

        A_appeared.add(now)
        now = now * 10 + 9
        now %= A

    B_cycle = -1
    B_appeared = set([0])
    now = 9
    for i in range(1, B + 100):
        if now in B_appeared:
            if now == 0:
                B_cycle = i
            break

        B_appeared.add(now)
        now = now * 10 + 9
        now %= B

    if A_cycle == -1:
        print(-1)
        return

    if B_cycle == -1:
        print(N(A_cycle * K))
    else:
        miss_cycle = lcm(A_cycle, B_cycle) // A_cycle
        if miss_cycle == 1:
            print(-1)
            return

        x = A_cycle * (K // (miss_cycle - 1) * miss_cycle + K % (miss_cycle - 1))

        # これを忘れてたので注意！
        if K % (miss_cycle - 1) == 0:
            x -= A_cycle

        print(N(x))


solve()
