import numpy as np
import matplotlib.pyplot as plt
from lemn import varpi,lemn

s = np.linspace(-varpi/2, varpi/2, 100)
r,_ = lemn(s) # r = sinlemn(s)

# plot s = \int_0^r dx/sqrt(1-x^4)
plt.figure(figsize=(5,2.7))
plt.subplot2grid((1,7), (0,0), colspan=3, aspect='equal')
plt.plot(r,s,'r')
plt.grid('on')
plt.box('off')
plt.xlabel(r'$r$')
plt.ylabel(r'$\alpha$')
plt.yticks((-1,0,1))

# plot inverse funciton of s = \int_0^r dx/sqrt(1-x^4)
plt.subplot2grid((1,7), (0,3), colspan=4, aspect='equal')
plt.plot(s,r,'r')
plt.grid('on')
plt.box('off')
plt.xlabel(r'$\alpha$')
plt.ylabel(r'$r$')
plt.yticks((-1,0,1))

plt.tight_layout()
plt.savefig('fig2.eps')
plt.show()
