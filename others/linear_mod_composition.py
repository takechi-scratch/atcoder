# f(x)=ax+b の一次関数を、初期値NにM回適用したときの値
# 繰り返し二乗法で余りを高速に求める
# ダブリングとか


def linear_mod_composition(a: int, b: int, N: int, M: int, MOD: int = 998244353) -> int:
    """f(x)=ax+b の一次関数を、初期値NにM回適用したときの値
    計算量: O(logM)

    Args:
        a (int): 関数の1次の係数
        b (int): 関数の定数項
        N (int): 初期値
        M (int): 繰り返し回数
        MOD (int, optional): Defaults to 998244353.

    Returns:
        int: 演算の結果
    """

    now_a, now_b = 1, 0
    for i in range(M.bit_length() - 1, -1, -1):
        now_b = now_b * (now_a + 1) % MOD
        now_a = (now_a * now_a) % MOD

        if (M >> i) & 1:
            now_a *= a
            now_b = a * now_b + b
            now_a %= MOD
            now_b %= MOD

    return (now_a * N + now_b) % MOD


linear_mod_composition(2, 11, 73, 0)

if __name__ == "__main__":
    MOD = 998244353
    for i in range(20):
        print(f"linear_mod_composition(10, 9, 0, {i}) =", linear_mod_composition(10, 9, 0, i))
        assert linear_mod_composition(10, 9, 0, i, MOD) == (10**i - 1) % MOD

    import random

    print("\ntesting samples...")
    for _ in range(10000):
        a = random.randint(0, 100)
        b = random.randint(0, 100)
        N = random.randint(0, 100)
        M = random.randint(0, 100)
        MOD = random.randint(1, 1000)

        expected = N % MOD
        for _ in range(M):
            expected = (a * expected + b) % MOD

        actual = linear_mod_composition(a, b, N, M, MOD)

        print(f"linear_mod_composition({a}, {b}, {N}, {M}, {MOD}) =", actual)
        assert actual == expected

    print("all test passed!")
