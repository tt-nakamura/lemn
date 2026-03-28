import numpy as np
import sympy as sp
from numpy.polynomial import polynomial as P
from sympy.abc import x
from lemn import lemn, varpi

def SqrRoot(n):
    """ floor(sqrt(n)) for huge integer n """
    x,y = n+1,n
    while x>y: x,y = y, (y + n//y)//2
    return x

def FactorPrime(p):
    """ given a prime number p where p==1 (mod 4),
    return x,y such that x*x + y*y = p and x>y>0
      by cornacchia algorithm
    referece: H. Wada
      "Prime Factorization by Computers" (in Japanese) p69
    """
    x,y = p, sp.sqrt_mod(p-1, p)
    s = SqrRoot(p)
    while x>s: x,y = y,x%y
    return x,y

def MinPoly(p):
    """ minimal polynomial for leminiscate arc division
    p = prime integer; divide lemniscate into p equal arcs
    return 1d-array of coefficients (in ascending order)
    # When p is large, result is unreliable because of
    # rounding error. I checked its correctness for p<=11.
    """
    if not sp.isprime(p):
        raise RuntimeError('p is not prime')

    # k = {gaussian integers relatively prime to p}
    if p&3 == 3:# p is gaussian prime
        k = [a + 1j*b for a in range(p)
                      for b in range(p)]
        k.pop(0)
    else:# p is not gaussian prime
        x,y = FactorPrime(p)
        x,y = x+1j*y, x-1j*y
        k = [a*x + b*y for a in range(1,p)
                       for b in range(1,p)]

    z = 2*varpi/p * np.asarray(k)
    f = P.polyfromroots(lemn(z)[0])
    f = np.real_if_close(f)
    f = np.round(f).astype('int')
    return f

def sympify(c, x=x):
    """ c = 1d-array of polynomial coefficients
    return polynomial expression in sympy
    """
    return sum([c * x**i for i,c in enumerate(c) if c])

if __name__ == '__main__':
    print(sympify(MinPoly(3)))
    f = sympify(MinPoly(5)); print(f)
    print(sp.factor(f, extension=sp.sqrt(5)))
