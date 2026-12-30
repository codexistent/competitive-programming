import sys 

cin = sys.stdin.buffer.read()

def main():
    data = cin.split()
    n = int(data[0])
    f, m = [0] + [int(x) for x in data[1:n+1]], int(data[n + 1])

    mp = {b"C": 0, b"O": 1, b"W": 2}
    cw, tp = [int(x) for x in data[n + 2::2]], [mp[x] for x in data[n + 3::2]]

    # fwd pass
    pcur, pprev = [3]*(n + 1), [3]*m 
    for i in range(m):
        pcur[cw[i]], pprev[i] = tp[i], pcur[cw[i]]

    # dsu 
    p, sz = [i for i in range(n + 1)], [1]*(n + 1)
    ans, r = [""]*m, [0]*4

    def find(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    # build final night graph 
    for i in range(1, 1 + n):
        r[pcur[i]] += 1
        if pcur[i] == 3:
            j = find(f[i])
            if j != i:
                p[i] = j 
                sz[j] += sz[i]
                r[pcur[j]] += sz[i] 
                r[pcur[i]] -= sz[i]

    # backwd pass 
    for i in range(m - 1, -1, -1):
        ans[i] = f"{r[0]} {r[1]} {r[2]}"
        c = cw[i]

        r[pcur[c]] -= sz[c]
        pcur[c] = pprev[i]

        if pprev[i] == 3:
            j = find(f[c])
            if j != c:
                p[c] = j
                sz[j] += sz[c] 
            r[pcur[j]] += sz[c] 
        else:
            r[pcur[c]] += sz[c]

    print("\n".join(ans))

if __name__ == "__main__":
    main()
