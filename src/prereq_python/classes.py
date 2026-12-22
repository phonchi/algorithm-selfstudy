class Vertex:
    def __init__(self, name):
        self.name = name
        self.d = float("inf")
        self.pi = None

def relax(u, v, w):
    if u.d + w < v.d:
        v.d = u.d + w
        v.pi = u

s, a, b = Vertex("s"), Vertex("a"), Vertex("b")
s.d = 0
relax(s, b, 9)
relax(s, a, 3)
relax(a, b, 2)
for v in (s, a, b):
    print(v.name, v.d, v.pi.name if v.pi else "-")
