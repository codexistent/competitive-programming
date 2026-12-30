def solve():
    # find number of elements of smaller index
    # which are smaller than you
    n, r = int(input()), 0
    vs = sorted([(int(x), i + 1) for i, x in enumerate(input().split())])

    ft = [0]*(n + 1)
    def upd(i: int, v: int):
        while i <= n:
            ft[i] += v
            i += (i & -i)
    def qry(i: int) -> int:
        if i > 0:
            return ft[i] + qry(i - (i & -i))
        return 0

    stck, ct = [], 0
    for vi in vs:
        while len(stck) and stck[-1][0] != vi[0]:
            upd(stck[-1][1], 1)
            ct += 1
            stck.pop()

        r += min(qry(vi[1]), ct - qry(vi[1]))

        stck.append(vi)

    print(r)

def main():
    t = int(input())
    for _ in range(t): 
        solve()

if __name__ == "__main__":
    main()
