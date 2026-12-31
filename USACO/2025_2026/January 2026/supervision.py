M = 10**9 + 7

n, d = map(int, input().split())
r = [1, 0]

pw = [1] * (n + 1)
for i in range(n):
    pw[i + 1] = pw[i] * 2 % M 

c = 0
q, j = [], 0
for _ in range(n):
    p, t = map(int, input().split())

    while j < len(q) and q[j][0] < p - d:
        w = q[j][1] * pw[c - q[j][2]] % M
        r[0], r[1] = (r[0] + w) % M, (r[1] - w) % M
        j += 1 

    if t: 
        w = (r[0] + r[1]) % M 
        q.append((p, w, c))
        r[1] = (r[1] + w) % M
    else:
        r[1] = (r[1] * 2) % M
        c += 1 

print((sum(r) - 1) % M)
