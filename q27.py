import matplotlib.pyplot as plt

# 1. Create a figure with a defined size
fig = plt.figure(figsize=(10, 6))

# 2. Define the grid layout (2 rows, 3 columns) 
# ax1 is the top plot spanning all columns
ax1 = plt.subplot2grid((2, 3), (0, 0), colspan=3)
# ax2, ax3, ax4 are the three smaller plots on the bottom row
ax2 = plt.subplot2grid((2, 3), (1, 0))
ax3 = plt.subplot2grid((2, 3), (1, 1))
ax4 = plt.subplot2grid((2, 3), (1, 2))

# 3. Add pointed line graphs to each subplot
# Top Plot
ax1.plot([1, 2, 3, 4, 5], [10, 20, 15, 25, 30], marker='o', color='blue', label='Trend A')
ax1.set_title("Main Trend Analysis")

# Bottom Left
ax2.plot([1, 2, 3], [5, 2, 8], marker='s', color='red') # square marker
ax2.set_title("Metric 1")

# Bottom Center
ax3.plot([1, 2, 3], [10, 10, 10], marker='^', color='green') # triangle marker
ax3.set_title("Metric 2")

# Bottom Right
ax4.plot([1, 2, 3], [1, 5, 2], marker='d', color='purple') # diamond marker
ax4.set_title("Metric 3")

# 4. Adjust layout to ensure titles and labels don't overlap
plt.tight_layout()
plt.show()
