# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and compass constructions in the Lemniscate and the 17-gon"
#   arXiv:2410.14349

import numpy as np
import matplotlib.pyplot as plt
from lemn import curve,point

# doubling arc of lemniscate
# Figure 7 of Gomez-Molleda and Lario

x,y = curve()

plt.figure(figsize=(5,2.7))
plt.axes(aspect='equal')
plt.plot(x,y,'r')
plt.axhline(c='k')
plt.axvline(c='k')

a = np.linspace(0, np.pi)
x,y = np.cos(a), np.sin(a)
plt.plot(x,y,'k:')

x,y,r0,th0 = point(0.5, xy_only=False)
plt.text(x,y,'A',ha='center',va='bottom',fontsize=12)
x,y = np.cos(th0), np.sin(th0)
plt.plot([0,x],[0,y],'k:')
x,y = np.cos(2*th0), np.sin(2*th0)
plt.plot([0,x],[0,y],'b:')
plt.plot([x,x],[0,y],'b:')

a = (1 - r0**4)/r0**2/2
plt.plot([-a,0],[0,1],'b')
plt.plot([-1,0],[0,1],'b')
plt.text(-1.01,0,'B',ha='right',va='top',fontsize=12)
plt.text(-0.02,1,'C',ha='right',va='bottom',fontsize=12)
plt.text(-a,0,'D',ha='center',va='top',fontsize=12)
plt.text(x,0,'E',ha='center',va='top',fontsize=12)
plt.text(x,y,'F',ha='center',va='bottom',fontsize=12)

r,th = x+a, np.arctan2(1,a)
th = np.linspace(0,th)
x,y = -a + r*np.cos(th), r*np.sin(th)
plt.plot(x,y,'b:')

th = np.pi/4 - th[-1]
r = np.sqrt(np.cos(2*th))
x,y = np.cos(th), np.sin(th)
plt.plot([0,x],[0,y],'b')
plt.text(r*x, r*y, 'P', ha='center',va='bottom',fontsize=12)

plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.box('off')
plt.tight_layout()
plt.savefig('fig8.eps')
plt.show()
