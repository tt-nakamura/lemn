import numpy as np
import matplotlib.pyplot as plt
from lemn import curve

# draw unit lemniscate curve (x^2+y^2)^2 = x^2-y^2
x,y = curve()

plt.figure(figsize=(5,2.1))
plt.axes(aspect='equal')
plt.plot(x,y,'r')
plt.grid('on')
plt.box('off')
plt.xticks(np.r_[-1:1:11j])
plt.tight_layout()
plt.savefig('fig1.eps')
plt.show()
