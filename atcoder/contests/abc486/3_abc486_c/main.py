N, K = [int(x) for x in input().split()]
S = list(input())
mod_lights = [[] for _ in range(K)]
for i, x in enumerate(S):
    mod_lights[i % K].append(x)

ans = 0
for light in mod_lights:
    lighten = False
    for x in light:
        if x == "o":
            if not lighten:
                lighten = True
                ans += 1

        else:
            lighten = False

print(ans)
