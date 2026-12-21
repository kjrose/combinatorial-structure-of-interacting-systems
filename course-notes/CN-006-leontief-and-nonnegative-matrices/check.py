"""Exact rational verification of CN-006 identities; standard library only."""
from fractions import Fraction as F
from random import Random

def matrix(rows):
    return [[F(v) for v in row] for row in rows]

def ident(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]

def transpose(A):
    return [list(c) for c in zip(*A)]

def mm(A, B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def add(A,B):
    return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]

def sub(A,B):
    return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]

def inv(A):
    n=len(A)
    aug=[list(r)+e for r,e in zip(A,ident(n))]
    for j in range(n):
        k=next(k for k in range(j,n) if aug[k][j])
        aug[k],aug[j]=aug[j],aug[k]
        p=aug[j][j]
        aug[j]=[v/p for v in aug[j]]
        for i in range(n):
            if i==j: continue
            p=aug[i][j]
            aug[i]=[v-p*w for v,w in zip(aug[i],aug[j])]
    return [r[n:] for r in aug]

def leontief(A):
    return inv(sub(ident(len(A)),A))

def block(A,I,J):
    return [[A[i][j] for j in J] for i in I]

def depth(L):
    return [sum(c) for c in zip(*L)]

def block_checks(A,d):
    n=len(A); D=list(range(d)); C=list(range(d,n))
    DD=block(A,D,D); DF=block(A,D,C); FD=block(A,C,D); FF=block(A,C,C)
    L=leontief(A); LD=leontief(DD); LF=leontief(FF)
    LDD=block(L,D,D); LFD=block(L,C,D)
    K=mm(mm(mm(LD,DF),LF),FD)
    assert LDD==mm(leontief(K),LD)
    assert LFD==mm(mm(LF,FD),LDD)
    assert sub(LDD,LD)==mm(K,LDD)
    Tg=depth(L); Td=depth(LD); E=mm(FD,LD)
    excess=[a-b for a,b in zip(Tg[:d],Td)]
    assert excess==mm([Tg[d:]],E)[0]
    h=depth(E)
    assert all(0<=p<=1 for p in h)
    assert all(p*min(Tg[d:])<=v<=p*max(Tg[d:]) for p,v in zip(h,excess))
    assert all(v>=w for a,b in zip(LDD,LD) for v,w in zip(a,b))
    return L,Tg,Td,h

def shift_check(A,j,old_supplier,new_supplier,m):
    B=[r[:] for r in A]
    B[old_supplier][j]-=m; B[new_supplier][j]+=m
    assert all(v>=0 for r in B for v in r)
    L=leontief(A); LP=leontief(B)
    D=sub(B,A)
    assert sub(LP,L)==mm(mm(L,D),LP)
    T=depth(L); TP=depth(LP)
    g=m*(T[new_supplier]-T[old_supplier])
    assert [b-a for a,b in zip(T,TP)]==[g*v for v in LP[j]]
    assert depth(A)==depth(B)
    return B,T,TP

def main():
    A=matrix([[F(1,5),F(1,4)],[F(1,3),F(1,5)]])
    L,T,Td,h=block_checks(A,1)
    assert L==matrix([[F(240,167),F(75,167)],[F(100,167),F(240,167)]])
    assert Td==[F(5,4)] and T==[F(340,167),F(315,167)]
    assert h==[F(5,12)] and T[0]-Td[0]==F(525,668)
    assert L[0][0]-Td[0]==F(125,668)
    print("First exit:",h[0],"excess global depth:",T[0]-Td[0],"domestic re-entry:",L[0][0]-Td[0])

    A=matrix([[F(2,5),0],[F(1,10),F(7,10)]])
    B,T,TP=shift_check(A,0,0,1,F(1,10))
    assert T[0]==F(20,9) and TP[0]==F(50,21)
    assert TP[0]-T[0]==F(10,63)
    assert depth(leontief(block(A,[0],[0])))==[F(5,3)]
    assert depth(leontief(block(B,[0],[0])))==[F(10,7)]
    print("Global depth rises:",T[0],"to",TP[0],"; domestic depth falls:",F(5,3),"to",F(10,7))

    A=matrix([[0,F(1,2)],[0,0]])
    S=matrix([[1,1]]); W=matrix([[F(1,2)],[F(1,2)]])
    assert leontief(mm(mm(S,A),W))==matrix([[F(4,3)]])
    assert mm(mm(S,leontief(A)),W)==matrix([[F(5,4)]])
    C=matrix([[0,F(3,4)],[0,0]])
    assert depth(leontief(A))==[1,F(3,2)]
    assert depth(leontief(C))==[1,F(7,4)]

    # Positive productive examples, with column sums strictly below one.
    rng=Random(20261221)
    for _ in range(60):
        n=5; d=3
        A=[[F(rng.randint(1,3),4*n) for _ in range(n)] for _ in range(n)]
        assert all(v<1 for v in depth(A))
        L,T,Td,h=block_checks(A,d)
        j=rng.randrange(d); supplier=rng.randrange(d); foreign=rng.randrange(d,n)
        B,T,TP=shift_check(A,j,supplier,foreign,A[supplier][j]/2)
        Td2=depth(leontief(block(B,range(d),range(d))))
        assert all(y<=x for x,y in zip(Td,Td2)) and Td2[j]<Td[j]
        block_checks(B,d)
    print("All CN-006 identities passed: worked examples and 60 seeded rational systems.")

if __name__=="__main__":
    main()
