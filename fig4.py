import numpy as np
import matplotlib.pyplot as plt

# ruler and compass solution of x^2 - a*x + b = 0
# as intersection points of
# circle with diameter AB, A(a,b), B(0,1)
# and line y=0

a,b = 2,1/2

c,d = a/2, (b+1)/2
p = np.sqrt(c**2 - b)
p,q = c-p,c+p
r = np.hypot(c, d-1)
t = np.linspace(0, 2*np.pi, 100)
x,y = c + r*np.cos(t), d + r*np.sin(t)

plt.figure(figsize=(5,4))
plt.axes(aspect='equal')
plt.axis((-0.2, 2.2, -0.3, 1.5))
plt.axhline(c='k')
plt.axvline(c='k')

plt.plot([0,a],[1,b],'b:')
plt.plot(x,y,'r')
plt.scatter(c,d,10,'b')
plt.text(-0.01,-0.01,'O',ha='right',va='top',fontsize=12)
plt.text(a,b,'A',ha='left',va='center',fontsize=12)
plt.text(-0.01,1,'B',ha='right',va='center',fontsize=12)
plt.text(-0.01,b,'C',ha='right',va='top',fontsize=12)
plt.text(p,-0.01,'D',ha='right',va='top',fontsize=12)
plt.text(q,-0.01,'E',ha='left',va='top',fontsize=12)
plt.box('off')
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig4.eps')
plt.show()
