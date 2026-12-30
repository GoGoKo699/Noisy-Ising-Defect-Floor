"""Check every noise location by replaying the gated bit dynamics."""
from math import ceil, log2


def schedule(length, reach):
    left = list(range(0, length, reach))
    layers = [[(i, j)] for i, j in zip(left, left[1:])]
    live = [(i, min(length, i+reach)) for i in left]
    while any(b-a > 1 for a,b in live):
        layer, children = [], []
        for a,b in live:
            if b-a > 1:
                m = (a+b)//2
                layer.append((a,m))
                children.extend([(a,m),(m,b)])
        layers.append(layer)
        live = children
    return layers


def contiguous(length, layers):
    for t in range(len(layers)):
        for j in range(length):
            x = [0]*length
            x[j] = 1
            for layer in layers[t+1:]:
                for a,b in layer:
                    x[b] ^= x[a]
            z = [i for i,v in enumerate(x) if v]
            if z and z[-1]-z[0]+1 != len(z):
                return False
    return True


count = 0
for n in range(1, 42):
    for r in range(1, n+3):
        S = schedule(n,r)
        seeds = {0}
        for layer in S:
            assert len({i for gate in layer for i in gate}) == 2*len(layer)
            for a,b in layer:
                assert a in seeds and b not in seeds and 0 < b-a <= r
                seeds.add(b)
        assert len(seeds) == n
        assert len(S) <= ceil(n/r)-1+ceil(log2(min(n,r)))
        assert contiguous(n,S)
        count += 1
assert not contiguous(4, [[(0,1)],[(0,2),(1,3)]])
print("Verified block/range pairs:", count)
