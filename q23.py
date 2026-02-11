import matplotlib.pyplot as plt

# Data for the line
x = [0, 10, 20, 30, 40, 50]
y = [0, 30, 60, 90, 120, 150]

plt.plot(x, y, color='blue')
plt.xlabel('x - axis')
plt.ylabel('y - axis')
plt.title('Draw a line.')
plt.show()
