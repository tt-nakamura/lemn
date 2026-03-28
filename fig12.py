# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and compass constructions in the Lemniscate and the 17-gon"
#   arXiv:2410.14349

import numpy as np
import matplotlib.pyplot as plt

# add and subtract arcs of lemniscate
# Figure 10 of Gomez-Molleda and Lario

r2,s2 = 0.8,0.2

plt.figure(figsize=(5,2.1))
plt.axes(aspect='equal')

plt.axhline(c='k')
plt.axvline(c='k')

th = np.linspace(0,np.pi/5)
x,y = np.cos(th), np.sin(th)
plt.plot(x,y,'k:')

th,ph = np.arctan(r2), np.arctan(s2)
c = np.sqrt(2*np.sin(2*th)*np.cos(2*ph))
x,y = np.cos(th-ph), np.sin(th-ph)
a,b = c/x, y/x

plt.plot([1,1],[0,b],'b',
         [0,1],[0,b],'b',
         [x,x-c],[y,y],'b',
         [1,1-a],[b,b],'b',
         [0,1-a],[0,b],'b')
plt.text(-0.01,-0.01,'O',ha='right',va='top',fontsize=12)
plt.text(1,b,'E',ha='left',va='center',fontsize=12)
plt.text(x-0.01,y-0.01,'F',ha='center',va='top',fontsize=12)
plt.text(x-c,y,'G',ha='right',va='top',fontsize=12)
plt.text(1-a,b,'H',ha='right',va='top',fontsize=12)
plt.text(1,-0.01,'I',ha='center',va='top',fontsize=12)

plt.box('off')
plt.tick_params(left=False,labelleft=False,
                bottom=False,labelbottom=False)
plt.tight_layout()
plt.savefig('fig12.eps')
plt.show()
