# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and Compass Constructions of the Equilateral Triangle
#   and Pentagon in the Lemniscate Curve"
#   Mathematical Intelligencer 41 (2019) 17

import matplotlib.pyplot as plt
from lemn import curve,point,varpi

# equilateral pentagon
# Figure 6 of Gomez-Molleda and Lario

plt.figure(figsize=(5,2.1))
plt.axes(aspect='equal')

x,y = curve()
plt.plot(x,y,'r')

x,y = point(2*varpi/5)
plt.scatter([x,-x],[y,-y],10,'k')
plt.plot([x,-x],[y,-y],'b:')
plt.text(x,y,'P',ha='left',va='bottom',fontsize=12)
plt.text(-x,-y,'S',ha='right',va='top',fontsize=12)

x,y = point(4*varpi/5)
plt.plot([x,-x],[y,-y],'b:')
plt.scatter([x,-x],[y,-y],10,'k')
plt.text(x,y,'Q',ha='right',va='top',fontsize=12)
plt.text(-x,-y,'R',ha='left',va='bottom',fontsize=12)
plt.text(0,0,'O',ha='center',va='bottom',fontsize=12)

plt.box('off')
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig16.eps')
plt.show()
