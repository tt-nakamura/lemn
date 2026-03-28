# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and Compass Constructions of the Equilateral Triangle
#   and Pentagon in the Lemniscate Curve"
#   Mathematical Intelligencer 41 (2019) 17

import numpy as np
import matplotlib.pyplot as plt
from lemn import curve

# equilateral pentagon
# Figure 7-9 of Gomez-Molleda and Lario

plt.figure(figsize=(5,4.8))
plt.axes(aspect='equal')

plt.axhline(c='k')
plt.axvline(c='k')

x,y = curve()
plt.plot(x,y,'r')

sqrt5 = np.sqrt(5)
th = np.linspace(0, np.arctan(0.5))
x,y = 2 - sqrt5*np.cos(th), sqrt5*np.sin(th)
plt.plot(x,y,'b:')
plt.text(x[0],0,'A',ha='center',va='top',fontsize=12)
c = 2*x[0]
plt.plot([c,c,0],[0,c,c],'b:')
plt.text(c,0,'B',ha='right',va='bottom',fontsize=12)
plt.text(0,c,'C',ha='left',va='center',fontsize=12)
plt.text(c,c,'D',ha='right',va='top',fontsize=12)

a,b,r = (c+1)/2, c/2, np.hypot(c-1,c)/2
th = np.linspace(0, 2*np.pi)
x,y = a + r*np.cos(th), b + r*np.sin(th)
plt.plot(x,y,'b')

y1 = 2 - sqrt5 + np.sqrt(5 - 2*sqrt5)
y2 = 2 - sqrt5 - np.sqrt(5 - 2*sqrt5)
plt.text(-0.01,y1,'E',ha='right',va='bottom',fontsize=12)
plt.text(-0.01,y2,'F',ha='right',va='top',fontsize=12)

plt.box('off')
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig17.eps')
plt.show()
