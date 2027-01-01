for _ in range(int(input())):
    n, m = map(int, input().split())
    g = [{} for i in range(n + 1)]

    for i in range(m):
        x, y, c = input().split()
        x, y = int(x), int(y)

        g[x].setdefault(c, []).append(y)
        g[y].setdefault(c, []).append(x)

    q, d, s = [1], {1: 0}, 0
    while len(q):
        c = min(min(g[x], default="~") for x in q)
        s += 1

        q2 = []
        for x in q:
            for y in g[x].get(c, []):
                if y not in d:
                    d[y] = s
                    q2.append(y)
        q = q2

    print(*(d.get(i,-1) for i in range(1, n+1))) 
