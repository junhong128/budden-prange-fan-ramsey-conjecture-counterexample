from itertools import combinations
S={1,3,7,12,17,22,26,28}
N=[{(i+x)%29 for x in S} for i in range(29)]
assert all(N[i].isdisjoint(N[j]) for i in range(29) for j in N[i])
def find(A,B):
    if len(A)==8:yield frozenset(A);return
    while len(A)+len(B)>=8:
        v=B.pop()
        yield from find(A+[v],B-N[v])
C=set(find([],set(range(29))))
assert C==set(map(frozenset,N)) and len(C)==29
assert all(len(x&y)!=1 for x,y in combinations(C,2))
print('Red 8-cliques',len(C),'intersection sizes',sorted({len(x&y) for x,y in combinations(C,2)}))
