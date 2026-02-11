import matplotlib.pyplot as plt
import numpy as np

x = np.random.rand(30)
y = np.random.rand(30)
sizes = np.random.rand(30) * 1000
colors = np.random.rand(30)

plt.scatter(x, y, s=sizes, c=colors, alpha=0.8, edgecolors='black')
plt.xlabel('X')
plt.ylabel('Y')
plt.show()
