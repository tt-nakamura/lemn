# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and compass constructions in the Lemniscate and the 17-gon"
#   arXiv:2410.14349

import matplotlib.pyplot as plt
from lemn import curve,point,varpi

# halving arc of lemniscate
# Figure 3 of Gomez-Molleda and Lario

s = [0.5, 1, (1 + varpi)/2]
x,y = curve()

plt.figure(figsize=(5,2.1))
plt.axes(aspect='equal')
plt.plot(x,y,'r')

x,y = point(s)
plt.scatter(x,y,10,'k')
plt.box('off')
plt.text(0,0.01,'O',ha='center',va='bottom',fontsize=12)
plt.text(x[0],y[0],'P',ha='right',va='bottom',fontsize=12)
plt.text(x[1],y[1],'A',ha='left',va='bottom',fontsize=12)
plt.text(x[2],y[2],"P$'$",ha='center',va='bottom',fontsize=12)
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig5.eps')
plt.show()
