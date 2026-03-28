# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and compass constructions in the Lemniscate and the 17-gon"
#   arXiv:2410.14349

import numpy as np
import matplotlib.pyplot as plt

# add and subtract arcs of lemniscate
# Figure 9 of Gomez-Molleda and Lario

r2,s2 = 0.8,0.2
th,ph = np.arctan(r2), np.arctan(s2)
a,b = np.sin(2*th), 2*np.cos(2*ph)

plt.figure(figsize=(5,2.5))
plt.axes(aspect='equal')

plt.axhline(c='k')
plt.axvline(c='k')

c,r = (-a+b)/2, (a+b)/2
th = np.linspace(0, np.pi)
x,y = c + r*np.cos(th), r*np.sin(th)
c = np.sqrt(a*b)

plt.plot(x,y,'b')
plt.text(-a,-0.02,r"$-\sin2\theta'$",ha='center',va='top',fontsize=12)
plt.text(b,-0.02,r"$2\cos2\phi'$",ha='center',va='top',fontsize=12)
plt.text(-0.02,c,'c',ha='right',va='bottom',fontsize=12)

plt.box('off')
plt.tick_params(left=False,labelleft=False,
                bottom=False,labelbottom=False)
plt.tight_layout()
plt.savefig('fig11.eps')
plt.show()
