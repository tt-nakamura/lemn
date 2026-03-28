# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and compass constructions in the Lemniscate and the 17-gon"
#   arXiv:2410.14349

import numpy as np
import matplotlib.pyplot as plt
from lemn import curve,point

# add and subtract arcs of lemniscate
# Figure 11 of Gomez-Molleda and Lario

a,b = 0.9,0.6

plt.figure(figsize=(5,3.2))
plt.axes(aspect='equal')

plt.axhline(c='k')
plt.axvline(c='k')

x,y = curve()
plt.plot(x,y,'r')

x,y = point(a)
plt.scatter(x,y,10,'k')
plt.text(x,y,'A',ha='center',va='bottom',fontsize=12)

x,y = point(b)
plt.scatter(x,y,10,'k')
plt.text(x,y,'B',ha='center',va='bottom',fontsize=12)

x,y,u,phi = point(a+b, xy_only=False)
plt.text(x,y,'P',ha='left',va='top',fontsize=12)
x,y,v,psi = point(a-b, xy_only=False)
plt.text(x,y,'Q',ha='right',va='bottom',fontsize=12)

th = np.linspace(-phi, phi)
x,y = u*np.cos(th), u*np.sin(th)
plt.plot(x,y,'b:')
plt.text(u,-0.01,'L',ha='right',va='bottom',fontsize=12)

th = np.linspace(-psi, psi)
x,y = v*np.cos(th), v*np.sin(th)
plt.plot(x,y,'b:')
plt.text(v,-0.01,'M',ha='left',va='bottom',fontsize=12)

a,b = u+v, u*v
r,c,d = np.hypot(a,b-1)/2, a/2, (b+1)/2
th = np.arctan2(d-1,c)
th = np.linspace(th, th+np.pi)
x,y = c - r*np.cos(th), d - r*np.sin(th)
plt.plot(x,y,'b')
plt.plot([a,0],[b,1],'k:')
plt.text(a,b,'J',ha='left',va='center',fontsize=12)
plt.text(0.01,1,'K',ha='left',va='bottom',fontsize=12)

plt.box('off')
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig13.eps')
plt.show()




