# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and Compass Constructions of the Equilateral Triangle
#   and Pentagon in the Lemniscate Curve"
#   Mathematical Intelligencer 41 (2019) 17

import numpy as np
import matplotlib.pyplot as plt
from lemn import curve,point,varpi

# equilateral triangle
# Figure 4 of Gomez-Molleda and Lario

sqrt3 = np.sqrt(3)

plt.figure(figsize=(5,3.6))
plt.axes(aspect='equal')

plt.axvline(c='k')
plt.axhline(c='k')

x,y = curve()
plt.plot(x,y,'r')

#th = np.linspace(5*np.pi/4, 33*np.pi/24)
th = np.linspace(5*np.pi/4, 3*np.pi/2)
x,y = 1 + 2*np.cos(th), 1 + 2*np.sin(th)
plt.plot(x,y,'b:')

plt.text(-0.01,1-sqrt3,'A',ha='right',va='top',fontsize=12)

th = np.linspace(0, -np.pi/2)
x,y = np.cos(th), np.sin(th)
plt.plot(x,y,'k:')

x,y = np.sqrt(2*sqrt3-3), 1-sqrt3
plt.plot([0,x],[y,y],'b:',
         [0,x],[0,y],'b:')
plt.text(x,y,'B',ha='left',va='top',fontsize=12)

x,y,r,th = point(2*varpi/3, xy_only=False)
plt.text(x,y,'P',ha='left',va='bottom',fontsize=12)
plt.text(-x,-y,'Q',ha='center',va='bottom',fontsize=12)
x,y = np.cos(th), np.sin(th)
plt.plot([-x,x],[-y,y],'b')

plt.box('off')
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig14.eps')
plt.show()
