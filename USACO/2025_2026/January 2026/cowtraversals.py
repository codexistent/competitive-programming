import sys 

def main():
    cin = sys.stdin.buffer.read().split()
    n, mp = int(cin[0]), {b"C": 0, b"O": 1, b"W": 2}

    f = [0] + [int(x) for x in cin[1:(n + 1)]]
    m = int(cin[n + 1])
    cw, tp = [int(x) for x in cin[(n + 2)::2]], [mp[i] for i in cin[(n + 3)::2]]

    # fwd traversal
    pt, pv = [3]*(n + 1), [3]*m 
    for i in range(m):
        pt[cw[i]], pv[i] = tp[i], pt[cw[i]]

    # set up dsu 
    p, sz = [i for i in range(n + 1)], [1]*(n + 1)
    def find(x):
        while x != p[x]:
            p[x] = p[p[x]]
            x = p[x]
        return x

    ans, r = [""]*m, [0]*4
    for i in range(1, n + 1):
        if pt[i] == 3:
            j = find(f[i])
            if i != j: 
                p[i] = j 
                sz[j] += sz[i]
    for i in range(1, n + 1):
        if p[i] == i: 
            r[pt[i]] += sz[i]

    # bwd traversal 
    for i in range(m-1, -1, -1):
        ans[i] = f"{r[0]} {r[1]} {r[2]}"
        c = cw[i]

        r[pt[c]] -= sz[c]
        pt[c] = pv[i]

        if pt[c] == 3:
            j = find(f[c])
            if j != c:
                p[c] = j
                sz[j] += sz[c] 
                r[pt[j]] += sz[c]
        else:
            r[pt[c]] += sz[c]

    print("\n".join(ans))

if __name__ == "__main__":
    main()
