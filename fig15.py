# reference: M. A. Gomez-Molleda and J.-C. Lario
#  "Ruler and Compass Constructions of the Equilateral Triangle
#   and Pentagon in the Lemniscate Curve"
#   Mathematical Intelligencer 41 (2019) 17

import numpy as np
import matplotlib.pyplot as plt
from lemn import curve,point,varpi

# equilateral hexagon
# Figure 5 of Gomez-Molleda and Lario

plt.figure(figsize=(5,2.3))
plt.axes(aspect='equal')

x,y = curve()
plt.plot(x,y,'r')

x,y = point(varpi/3)
plt.text(0,0,'O',ha='center',va='bottom',fontsize=12)
plt.text(x,-y,'P',ha='left',va='top',fontsize=12)
plt.text(-x,y,'Q',ha='right',va='bottom',fontsize=12)
plt.text(x,y,'R',ha='left',va='bottom',fontsize=12)
plt.text(-x,-y,'S',ha='right',va='top',fontsize=12)

plt.plot([x,x,-x,-x,x], [y,-y,y,-y,y],'b:')

plt.box('off')
plt.tick_params(left=False, labelleft=False,
                bottom=False, labelbottom=False)
plt.tight_layout()
plt.savefig('fig15.eps')
plt.show()
