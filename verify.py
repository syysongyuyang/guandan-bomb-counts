"""Verify Theorem 4.6 using exact arithmetic.
Run with Python 3.8+; only the standard library is needed.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import csv

# Lists of coefficients in increasing powers of x.
def add(p,q,sign=1):
    result = list(p)+[0]*max(0,len(q)-len(p))
    for i,a in enumerate(q):
        result[i] += sign*a
    return result

def product(p,q):
    out = [0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            out[i+j] += a*b
    return out

def choose(k,h,n):
    """Polynomial binomial(k*(h+x), n)."""
    p = [F(1)]
    for j in range(n):
        p = [v/(j+1) for v in product(p,[k*h-j,k])]
    return p

def large(h):
    """Q(h+x), T(h+x) for h >= 14. All jokers cannot fit in a 27-card hand."""
    # Multiply the 13 rank factors, keeping terms up to t^27.
    rank = [choose(4,h,i) for i in range(4)]
    rows = [[1]]
    for _ in range(13):
        nxt = [[0] for _ in range(min(28,len(rows)+3))]
        for i,p in enumerate(rows):
            for j,q in enumerate(rank):
                if i+j<28:
                    nxt[i+j] = add(nxt[i+j],product(p,q))
        rows = nxt
    # Coefficient of t^27 after multiplying by the joker factor.
    total = [0]
    for i in range(28):
        total = add(total,product(rows[i],choose(2,h,27-i)))
    return total,choose(54,h,27)

def direct_counts(d):
    # Direct integer evaluation using the full joker factor of Corollary 4.5.
    p = [comb(2*d,k) if k<2*d else 0 for k in range(28)]
    for _ in range(13):
        p = [sum(comb(4*d,j)*p[i-j] for j in range(min(i,3)+1)) for i in range(28)]
    return p[27],comb(54*d,27)

def H(d):
    q,t = direct_counts(d)
    u,v = direct_counts(d+1)
    return q*v-u*t

def theorem():
    q,t = large(14)
    u,v = large(15)
    c = add(product(q,v),product(u,t),-1)
    assert len(c)==55 and c[53:]==[0,0]
    c = c[:53]
    small = [H(d) for d in range(2,14)]
    assert min(c)==c[52]>10**36
    assert min(small)==small[0]>10**54
    for x in range(53):
        assert sum(v*x**j for j,v in enumerate(c))==H(14+x)
    print("min c_j = c_52 =",min(c))
    print("min H(d) for 2 <= d <= 13 is H(2) =",min(small))
    return ([["quantity","index","exact numerator","exact denominator"]]
            + [["c_j",j,a.numerator,a.denominator] for j,a in enumerate(c)]
            + [["H(d)",d,h,1] for d,h in enumerate(small,2)])


def check_csv(name, rows):
    import io
    path = Path(__file__).with_name(name)
    result = io.StringIO()
    csv.writer(result, lineterminator="\n").writerows(rows)
    if REGENERATE:
        path.write_bytes(result.getvalue().encode("utf8"))
    elif path.read_text(encoding="utf8") != result.getvalue():
        raise ValueError(f"Computed results disagree with {name}")
    print(f"{name}: {len(rows)-1} entries verified")


if __name__ == "__main__":
    import argparse
    if not __debug__:
        raise RuntimeError("Please run without -O so that verification checks are enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regenerate", action="store_true",
                        help="Replace the CSV file with recomputed results.")
    REGENERATE = parser.parse_args().regenerate
    check_csv("theorem_4_6.csv", theorem())
