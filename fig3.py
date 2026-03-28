import numpy as np
import matplotlib.pyplot as plt
from lemn import lemn

# plot sinlemn(t) and coslenm(t)
t = np.linspace(-4,8)
s,c = lemn(t)

plt.figure(figsize=(5,1.1))
plt.axes(aspect='equal')
plt.plot(t,s,'r',label='sl')
plt.plot(t,c,'b',label='cl')
plt.xlim((-4,12))
plt.xticks(np.r_[-4:8:7j])
plt.box('off')
plt.grid('on')
plt.legend()
plt.tight_layout()
plt.savefig('fig3.eps')
plt.show()
