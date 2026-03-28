import numpy as np
from scipy.special import ellipj,ellipk

sqrt2 = np.sqrt(2)
varpi = ellipk(0.5)*sqrt2 # 2\int_0^1 dx/sqrt(1-x^4)

def lemn(t):
    """ t = arclength from (0,0): any shape
    return sinlemn(t), coslemn(t): same shape as t
    sinlemn(t) = inverse function of t = \int_0^s dx/sqrt(1-x^4)
    coslemn(t) = inverse function of t = \int_c^1 dx/sqrt(1-x^4)
    """
    t = np.asarray(t)
    s,c,d,_ = ellipj(sqrt2*t, 0.5)
    return s/d/sqrt2, c

def point(t, xy_only=True):
    """ point (x,y) on unit lemniscate (x^2+y^2)^2 = x^2-y^2
    t = arclength from (0,0): any shape
    if xy_only, return x,y: each same shape as t
    otherwise, return x,y,r,th: each same shape as t
    r,th = polar coordinates of (x,y)
    """
    t = np.asarray(t)
    r,_ = lemn(t)
    th = np.arccos(r**2)/2
    t = (t//(varpi/2)).astype('int')%4
    th = np.where((t+1)&2, -th, th)
    x,y = r*np.cos(th), r*np.sin(th)
    if xy_only: return x,y
    return x,y,r,th

def curve(N=128):
    """ all points on unit lemniscate (x^2+y^2)^2 = x^2-y^2
    N = number of points
    return x,y: each 1d-array of shape(N)
    """
    return point(np.linspace(0, 2*varpi, N))
