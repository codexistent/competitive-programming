class DSU:
    def __init__(self, n: int):
        self.n = n
        self.p = [i for i in range(0, n + 1)]
        self.sz = [1]*(n + 1)

    def find(self, x: int) -> int:
        if self.p[x] == x:
            return x
        self.p[x] = self.find(self.p[x])
        return self.p[x]

    def merge(self, a: int, b: int) -> bool:
        a, b = self.find(a), self.find(b)
        if a == b:
            return False 

        if self.sz[a] < self.sz[b]:
            a, b = b, a

        self.sz[a] += self.sz[b]
        self.p[a] = self.p[b] = a

        return True
