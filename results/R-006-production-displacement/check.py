"""Exact-arithmetic verification of R-006; no empirical data are used."""
from random import Random
from sympy import Matrix, Rational as Q, eye, ones, zeros


def stats(A, m):
    """First m industries domestic; supplier rows, buyer columns."""
    n = A.rows
    L = (eye(n) - A).inv()
    P = (eye(m) - A[:m, :m]).inv()
    T = ones(1, n) * L
    p = ones(1, m) * P
    J = eye(n)[:, :m]
    E = T[:, :m] - p
    assert L[:, :m] == J * P + L[:, m:] * A[m:, :m] * P
    assert E == T[:, m:] * A[m:, :m] * P
    assert all(v >= 0 for v in E)
    return L, P, T, p, E


def measures(A, j, m=2):
    L, P, T, p, E = stats(A, m)
    h = sum(L[:m, j])
    f = sum(L[m:, j])
    return (T[j], p[j], h, f, E[j])


def transfer(A, j, d, f, e):
    B = A.copy()
    B[d, j] -= e
    B[f, j] += e
    assert min(B) >= 0
    assert ones(1, A.rows) * A == ones(1, A.rows) * B
    assert max(sum(B[:, i]) for i in range(B.cols)) < 1
    return B


def check_single(A, m, j, d, f, e, y):
    B = transfer(A, j, d, f, e)
    L, P, T, p, E = stats(A, m)
    L1, P1, T1, p1, E1 = stats(B, m)
    assert T1 - T == e * (T[f] - T[d]) * L1[j, :]
    assert p1 - p == -e * p[d] * P1[j, :]
    denom = 1 - e * (L[j, f] - L[j, d])
    assert denom > 0
    assert L1[j, :] == L[j, :] / denom
    assert L1 * ones(A.rows, 1) - L * ones(A.rows, 1) == (
        e * sum(L1[j, :]) * (L[:, f] - L[:, d])
    )
    xj, zj = (L1 * y)[j], (P1 * y[:m, :])[j]
    delta = ((E1 - E) * y[:m, :])[0]
    assert delta == e * ((T[f] - T[d]) * xj + p[d] * zj)
    if xj > 0:
        r = zj / xj
        assert 0 <= r <= 1
        assert (delta > 0) == (T[f] - T[d] > -p[d] * r)
        assert (delta == 0) == (T[f] - T[d] == -p[d] * r)
    else:
        assert zj == delta == 0
    assert p1[j] < p[j]
    assert all(v <= 0 for v in p1 - p)
    assert (T1[j] > T[j]) == (T[f] > T[d])
    assert (T1[j] < T[j]) == (T[f] < T[d])
    return B


def check_multi(A, B, m, moves, y):
    L, P, T, p, E = stats(A, m)
    L1, P1, T1, p1, E1 = stats(B, m)
    x1, z1 = L1 * y, P1 * y[:m, :]
    g = sum(e * (T[f] - T[d]) * x1[j] for j,d,f,e in moves)
    py = -sum(e * p[d] * z1[j] for j,d,f,e in moves)
    assert ((T1 - T) * y)[0] == g
    assert ((p1 - p) * y[:m, :])[0] == py
    assert ((E1 - E) * y[:m, :])[0] == g - py
    assert all(v <= 0 for v in p1 - p)
    if all(T[f] >= T[d] for j,d,f,e in moves):
        assert all(v >= 0 for v in T1 - T)


def check_decomposition(A, B, y, y1):
    n = A.rows
    L, L1 = (eye(n)-A).inv(), (eye(n)-B).inv()
    T, T1 = ones(1,n)*L, ones(1,n)*L1
    intensity, routing = zeros(n), zeros(n)
    for j in range(n):
        c, c1 = sum(A[:,j]), sum(B[:,j])
        if c == c1 == 0:
            s = s1 = ones(n,1)/n
        else:
            s = A[:,j]/c if c else B[:,j]/c1
            s1 = B[:,j]/c1 if c1 else A[:,j]/c
        intensity[:,j] = (s+s1)*(c1-c)/2
        routing[:,j] = (c+c1)*(s1-s)/2
        assert sum(routing[:,j]) == 0
        assert sum(intensity[:,j]) == c1-c
    assert intensity + routing == B-A
    assert T1-T == T*(intensity+routing)*L1
    assert L1-L == L1*(B-A)*L
    assert T1*y1-T*y == (T+T1)*(y1-y)/2 + (T1-T)*(y+y1)/2


def main():
    # Exact examples in the note.
    examples = [
        (Matrix([[Q(1,4),Q(1,2),0],[0,0,0],[0,0,Q(3,4)]]),
         (Q(5,3),Q(5,3),Q(5,3),0,0),
         (Q(7,3),Q(4,3),Q(4,3),1,1)),
        (Matrix([[0,Q(1,2),0],[0,Q(1,4),Q(3,8)],[0,0,Q(1,2)]]),
         (2,2,2,0,0),
         (Q(28,9),Q(5,3),Q(20,9),Q(8,9),Q(13,9))),
        (Matrix([[0,Q(1,2),0,0],[0,0,0,0],[0,0,0,0],[Q(3,4),0,0,Q(3,4)]]),
         (3,Q(3,2),Q(3,2),Q(3,2),Q(3,2)),
         (Q(9,4),Q(5,4),Q(5,4),1,1)),
    ]
    for i, (A, before, after) in enumerate(examples, 1):
        y = eye(A.rows)[:,1]
        B = check_single(A,2,1,0,2,Q(1,4),y)
        assert measures(A,1) == before
        assert measures(B,1) == after
        print(f"Example {i}: {before} -> {after}")

    # Exact uniform-intensity instance, including a zero global response.
    A = Matrix([[Q(1,2),Q(1,2),0],[0,0,0],[0,0,Q(1,2)]])
    B = check_single(A,2,1,0,2,Q(1,4),eye(3)[:,1])
    assert stats(A,2)[2] == stats(B,2)[2] == Matrix([[2,2,2]])

    # Zero-intensity endpoint routing convention.
    A = zeros(3)
    B = Matrix([[0,Q(1,4),0],[0,0,0],[0,0,0]])
    check_decomposition(A,B,eye(3)[:,1],eye(3)[:,2])
    check_decomposition(B,A,eye(3)[:,1],eye(3)[:,2])

    rng = Random(606)
    trials = 120
    for trial in range(trials):
        n = rng.randint(3,6)
        m = rng.randint(2,n-1)
        # By construction max column sum <= n*3/(4*n) < 1.
        A = Matrix(n,n,lambda i,j: Q(rng.randrange(4),4*n))
        j, d, f = rng.randrange(m), rng.randrange(m), rng.randrange(m,n)
        if A[d,j] == 0:
            A[d,j] = Q(1,4*n)
        e = A[d,j] / 2
        y = Matrix([rng.randrange(4) if k < m else 0 for k in range(n)])
        B = check_single(A,m,j,d,f,e,y)
        # A second move from the still-available domestic mass.
        j2,d2,f2 = rng.randrange(m),rng.randrange(m),rng.randrange(m,n)
        e2 = B[d2,j2]/2
        C = transfer(B,j2,d2,f2,e2)
        check_multi(A,C,m,[(j,d,f,e),(j2,d2,f2,e2)],y)
        # Independently generated endpoint changes intensity and routing.
        H = Matrix(n,n,lambda i,j: Q(rng.randrange(4),4*n))
        y1 = Matrix([rng.randrange(4) for _ in range(n)])
        check_decomposition(A,H,y,y1)
    print(f"PASS: 3 worked examples, uniform-intensity and zero-intensity cases; {trials} seeded exact-rational systems (single, simultaneous, decomposition).")


if __name__ == "__main__":
    main()
