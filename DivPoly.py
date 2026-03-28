import sympy as sp
from sympy import I
from sympy.abc import x

def DivPoly(n, m=0, x=x):
    """ rational representation of lemniscate functions
    sinlemn(k*t), coslemn(k*t) in terms of x = sinlemn(t)
    n = real part of k: int, scalar
    m = imaginary part of k: int, scalar
    x = sympy symbol for sinlemn(t)
    return s,c: rational function in x (sympy expr)
    if m+n is odd,
      s = sinlemn(k*t)/sinlemn(t)
      c = coslemn(k*t)/coslemn(t)
    if m+n is even,
      s = sinlemn(k*t)/(sinlemn(t) * coslemn(t))
      c = coslemn(k*t)
    """
    s2 = x**2 # sinlemn(t)**2
    c2 = (1-s2)/(1+s2) # coslemn(t)**2
    if m: # n+im = complex number
        sn,cn = DivPoly(n,0,x)
        sm,cm = DivPoly(m,0,x)
        iscm = I*sm*cm

        if m&1:
            r = I*s2*sn*sm*cn
            if n&1:
                s = (sn/c2 + cn*iscm)/(cm - r)
                c = (cn - s2*sn*iscm)/(cm + r)
            else:
                s = (sn + cn*iscm)/(cm - r)
                c = (cn/c2 - s2*sn*iscm)/(cm + r)
        else:
            r = I*s2*c2*sn*sm*cn
            if n&1:
                s = (sn + c2*cn*iscm)/(cm - r)
                c = (cn - s2*sn*iscm)/(cm + r)
            else:
                s = (sn + cn*iscm)/(cm - r)
                c = (cn - s2*c2*sn*iscm)/(cm + r)

        return sp.cancel(s), sp.cancel(c)

    if n<0:
        s,c = DivPoly(-n,0,x)
        return -s,c

    if n==0: return 0,1

    def doubling(s,c,n):
        t = s2*s**2
        if not n&1: t *= c2
        t2 = t**2
        s = 2*s*c*(1 + t)/(1 + t2)
        t,t2 = 2*t, t2-1
        c = (t2 + t)/(t2 - t)
        return sp.cancel(s), sp.cancel(c), n<<1

    def increment(s,c,n):
        t = s2*s
        r = t*c*c2
        if n&1: s,c = s+c, c*c2
        else: s = s*c2 + c
        s = s/(1 - r)
        c = (c - t)/(1 + r)
        return sp.cancel(s), sp.cancel(c), n+1

    # repeated doubling
    s,c,k = 1,1,1
    for i in range(n.bit_length()-2,-1,-1):
        s,c,k = doubling(s,c,k)
        if n&(1<<i): s,c,k = increment(s,c,k)

    return s,c


if __name__ == '__main__':
    s,_ = DivPoly(3); print(s)
    s,_ = DivPoly(5); print(sp.factor(s))
