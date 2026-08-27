import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt('mock_data.txt')

x, y, yerr = data[:, 0], data[:, 1], data[:, 2]

plt.errorbar(x, y, yerr, capsize=3)
plt.xlabel(r'$x$')
plt.ylabel(r'$y$')
plt.title('Mock data plot')
plt.savefig('plots/mock_data.png', dpi=300)

