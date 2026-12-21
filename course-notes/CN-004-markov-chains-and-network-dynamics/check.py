"""Exact rational checks for the worked examples in CN-004."""
from fractions import Fraction as F

def matmul(A, B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]

def power(Q,k):
    R=identity(len(Q))
    for _ in range(k):
        R=matmul(R,Q)
    return R

def perm(p):
    return [[F(j==p[i]) for j in range(len(p))] for i in range(len(p))]

def returns(Q,pi,k,V=None):
    if V is None:
        V=range(len(Q))
    P=power(Q,k)
    return sum(pi[i]*P[i][i] for i in V)

def noisy(S,e):
    n=len(S)
    return [[(1-e)*v+e/n for v in row] for row in S]

def aggregate(Q,pi,blocks):
    weights=[sum(pi[i] for i in A) for A in blocks]
    M=[[sum(pi[i]*Q[i][j] for i in A for j in B)/w
        for B in blocks] for A,w in zip(blocks,weights)]
    return M,weights

def true_block_return(Q,pi,blocks,k):
    P=power(Q,k)
    return sum(pi[i]*P[i][j] for A in blocks for i in A for j in A)

def reverse(Q,pi):
    return [[pi[j]*Q[j][i]/pi[i] for j in range(len(Q))] for i in range(len(Q))]

def decompose(Q,pi,V,B):
    return (sum(pi[i]*Q[i][i]**2 for i in V),
            sum(pi[i]*Q[i][j]*Q[j][i] for i in V for j in V if i!=j),
            sum(pi[i]*Q[i][B]*Q[B][i] for i in V))

def main():
    pairs=perm([1,0,3,2])
    cycle4=perm([1,2,3,0])
    pi4=[F(1,4)]*4
    assert returns(pairs,pi4,2)==1 and returns(cycle4,pi4,2)==0
    A=noisy(pairs,F(1,2)); B=noisy(cycle4,F(1,2))
    for k in range(1,13):
        a=power(A,k); b=power(B,k)
        assert sorted(v for row in a for v in row)==sorted(v for row in b for v in row)
    assert (returns(A,pi4,2),returns(B,pi4,2))==(F(7,16),F(3,16))
    print("Noisy pairs versus cycle two-step returns:",returns(A,pi4,2),returns(B,pi4,2))

    Q=[[F(0),F(0),F(1)],[F(0),F(0),F(1)],[F(1,2),F(1,2),F(0)]]
    pi=[F(1,4),F(1,4),F(1,2)]
    V=[0,1]
    assert decompose(Q,pi,V,2)==(0,0,F(1,4))
    assert sum(decompose(Q,pi,V,2))==returns(Q,pi,2,V)
    K=[[Q[i][j] for j in V] for i in V]
    assert returns(K,pi,2,V)==0
    print("Boundary-only return:",returns(Q,pi,2,V),"; killed return:",returns(K,pi,2,V))

    # A less degenerate balanced positive augmented table, from a positive
    # doubly stochastic chain, checks all three terms simultaneously.
    Qp=noisy(perm([1,2,0]),F(1,3))
    pip=[F(1,3)]*3
    terms=decompose(Qp,pip,V,2)
    assert all(t>0 for t in terms)
    assert sum(terms)==returns(Qp,pip,2,V)
    print("Positive table three-term decomposition:",terms)

    q,p=aggregate(cycle4,pi4,[[0,2],[1,3]])
    assert returns(q,p,2)==true_block_return(cycle4,pi4,[[0,2],[1,3]],2)==1
    cycle3=perm([1,2,0]); pi3=[F(1,3)]*3
    blocks=[[0,1],[2]]
    q,p=aggregate(cycle3,pi3,blocks)
    assert returns(q,p,2)==F(2,3)
    assert true_block_return(cycle3,pi3,blocks,2)==F(1,3)
    print("Nonlumpable quotient vs true block return:",returns(q,p,2),true_block_return(cycle3,pi3,blocks,2))

    Q=[[F(3,4),F(1,4)],[F(1,2),F(1,2)]]
    assert power(Q,2)[0][0]==F(11,16)
    assert power(Q,2)[0][0]-Q[0][0]**2==F(1,8)
    assert [sum([F(2,3),F(1,3)][i]*Q[i][j] for i in range(2)) for j in range(2)]==[F(2,3),F(1,3)]

    Q=noisy(cycle3,F(1,4))
    for k in range(1,10):
        P=power(Q,k); Pr=power(reverse(Q,pi3),k)
        assert all(P[i][i]==Pr[i][i] for i in range(3))
    print("All CN-004 exact checks passed.")

if __name__=="__main__":
    main()
