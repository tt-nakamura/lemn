# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and compass constructions in the Lemniscate and the 17-gon"
#   arXiv:2410.14349

import numpy as np
import matplotlib.pyplot as plt
from lemn import curve,point

# halving arc of lemniscate
# Figure 5 and 6 of Gomez-Molleda and Lario

x,y = curve()

plt.figure(figsize=(5,2.7))
plt.axes(aspect='equal')
plt.plot(x,y,'r')
plt.axhline(c='k')
plt.axvline(c='k')

a = np.linspace(0, np.pi)
x,y = np.cos(a), np.sin(a)
plt.plot(x,y,'k:')

x,y,r,th = point(1, xy_only=False)
s = 1/np.cos(2*th)
t = np.tan(2*th)
u = s+t
r = np.hypot(u,1)

a = np.linspace(0, np.arctan2(1,u))
x,y = -u + r*np.cos(a), r*np.sin(a)
plt.plot(x,y,'b')
plt.scatter(-u,0,0)
plt.text(x[0],y[0],'E',ha='center',va='top',fontsize=12)
plt.text(-u,0,'D',ha='center',va='top',fontsize=12)

th = np.arccos(r-u)
x,y = r-u, np.sin(th)
plt.vlines(x,0,y,'b','dotted')
plt.plot([0,x],[0,y],'b:')
plt.text(x,y,'F',ha='center',va='bottom',fontsize=12)

r = np.sqrt(x)
x,y = np.cos(th/2), np.sin(th/2)
plt.plot([0,x],[0,y],'b')
plt.text(r*x,r*y,'P',ha='center',va='bottom',fontsize=12)

plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.box('off')
plt.tight_layout()
plt.savefig('fig7.eps')
plt.show()
