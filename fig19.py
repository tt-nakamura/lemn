import numpy as np
import matplotlib.pyplot as plt
from lemn import curve,point,varpi

# 15 points dividing lemniscate into 15 equal arcs

plt.figure(figsize=(5,2))
plt.axes(aspect='equal')

x,y = curve()
plt.plot(x,y,'r')

x,y = point(2*varpi/15*np.arange(15))
plt.scatter(x,y,10,'k')
plt.text(x[5],y[5],'P',ha='right',va='bottom',fontsize=12)
plt.text(x[6],y[6],'Q',ha='left',va='bottom',fontsize=12)

plt.box('off')
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig19.eps')
plt.show()
