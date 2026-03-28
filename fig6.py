# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and compass constructions in the Lemniscate and the 17-gon"
#   arXiv:2410.14349

import numpy as np
import matplotlib.pyplot as plt
from lemn import curve,point

# halving arc of lemniscate
# Figure 4 of Gomez-Molleda and Lario

x,y = curve()

plt.figure(figsize=(5,2.7))
plt.axes(aspect='equal')
plt.plot(x,y,'r')
plt.axhline(c='k')
plt.text(0,0,'O',ha='center',va='bottom',fontsize=12)

x,y,r,th = point(1, xy_only=False)
s = 1/np.cos(2*th)
t = np.tan(2*th)

plt.text(x,y,'A',ha='left',va='bottom',fontsize=12)
plt.plot([x,-1],[y,-np.tan(th)],'k:')
plt.plot([0,-2/s],[0,-2*t/s],'b')
plt.vlines(-1,0,-t,'b')
plt.text(-1,-t,'B',ha='left',va='top',fontsize=12)

a = np.linspace(np.pi/2, np.pi + 2*th)
x,y = -1 + t*np.cos(a), -t + t*np.sin(a)
plt.plot(x,y,'b')
plt.text(x[-1],y[-1],'C',ha='left',va='top',fontsize=12)

a = np.linspace(np.pi, np.pi + 2*th)
x,y = (s+t)*np.cos(a), (s+t)*np.sin(a)
plt.plot(x,y,'b')
plt.text(x[0],y[0],'D',ha='center',va='bottom',fontsize=12)

plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.box('off')
plt.tight_layout()
plt.savefig('fig6.eps')
plt.show()
