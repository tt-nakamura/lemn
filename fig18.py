# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and Compass Constructions of the Equilateral Triangle
#   and Pentagon in the Lemniscate Curve"
#   Mathematical Intelligencer 41 (2019) 17

import numpy as np
import matplotlib.pyplot as plt
from lemn import curve

# equilateral pentagon
# Figure 10 of Gomez-Molleda and Lario

plt.figure(figsize=(5,4.2))
plt.axes(aspect='equal')

plt.axhline(c='k')
plt.axvline(c='k')

x,y = curve()
plt.plot(x,y,'r')

th = np.linspace(-np.pi/2, np.pi/4)
x,y = np.cos(th), np.sin(th)
plt.plot(x,y,'k:')

sqrt5 = np.sqrt(5)
y1 = 2 - sqrt5 + np.sqrt(5 - 2*sqrt5)
y2 = 2 - sqrt5 - np.sqrt(5 - 2*sqrt5)
x1,x2 = np.sqrt(1-y1**2), np.sqrt(1-y2**2)
plt.plot([0,x1,0],[y1,y1,0],'b:')
plt.plot([0,x2,0],[y2,y2,0],'b:')

plt.text(-0.01,y1,'E',ha='right',va='center',fontsize=12)
plt.text(-0.01,y2,'F',ha='right',va='center',fontsize=12)
plt.text(x1,y1,'G',ha='left',va='center',fontsize=12)
plt.text(x2,y2,'H',ha='left',va='top',fontsize=12)

th = np.arctan2(y1,x1)/2
x,y = np.cos(th), np.sin(th)
plt.plot([-x,x],[-y,y],'b')
r = np.sqrt(np.cos(2*th))
x,y = r*x, r*y
plt.text(x,y,'P',ha='center',va='bottom',fontsize=12)
plt.text(-x,-y,'S',ha='center',va='bottom',fontsize=12)

th = np.arctan2(y2,x2)/2
x,y = np.cos(th), np.sin(th)
plt.plot([-x,x],[-y,y],'b')
r = np.sqrt(np.cos(2*th))
x,y = r*x, r*y
plt.text(x,y,'Q',ha='center',va='bottom',fontsize=12)
plt.text(-x,-y,'R',ha='center',va='bottom',fontsize=12)

plt.box('off')
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig18.eps')
plt.show()
