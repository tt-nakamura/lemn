# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and compass constructions in the Lemniscate and the 17-gon"
#   arXiv:2410.14349

import numpy as np
import matplotlib.pyplot as plt

# add and subtract arcs of lemniscate
# Figure 8 of Gomez-Molleda and Lario

r2,s2 = 0.8,0.2

plt.figure(figsize=(5,4.5))
plt.axes(aspect='equal')

plt.axhline(c='k')
plt.axvline(c='k')

plt.plot([0,1],[0,r2],'b',
         [0,1],[0,s2],'b',
         [1,1],[0,r2],'k:',
         [0,1],[r2,r2],'k:',
         [0,1],[s2,s2],'k:')

plt.text(-0.01,-0.01,'O',ha='right',va='top',fontsize=12)
plt.text(1.01,r2,'C',ha='left',va='center',fontsize=12)
plt.text(1.01,s2,'D',ha='left',va='center',fontsize=12)
plt.text(0,r2,r'$\cos2\theta$',ha='right',va='center',fontsize=12)
plt.text(0,s2,r'$\cos2\phi$',ha='right',va='center',fontsize=12)
plt.text(1,-0.01,'1',ha='center',va='top',fontsize=12)

th = np.linspace(0, np.pi/2)
x,y = np.cos(th), np.sin(th)
plt.plot(x,y,'k:')

th,ph = np.arctan(r2), np.arctan(s2)
x,y = np.cos(2*ph), np.sin(2*ph)
plt.plot([0,x,x],[0,y,0],'b:')
plt.text(x,-0.01,r"$\cos2\phi'$",ha='right',va='top',fontsize=12)
x,y = np.cos(2*th), np.sin(2*th)
plt.plot([0,x,0],[0,y,y],'b:')
plt.text(-0.01,y,r"$\sin2\theta'$",ha='right',va='center',fontsize=12)

plt.box('off')
plt.tick_params(left=False,labelleft=False,
                bottom=False,labelbottom=False)
plt.subplots_adjust(left=0.04, right=0.99, bottom=0.04, top=0.99)
plt.savefig('fig10.eps')
plt.show()
