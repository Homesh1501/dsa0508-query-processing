import matplotlib.pyplot as plt
import numpy as np

groups = ['Group1', 'Group2', 'Group3', 'Group4', 'Group5']
men_means = [22, 30, 35, 35, 26]
women_means = [25, 32, 30, 35, 29]
men_std = [4, 3, 4, 1, 5]
women_std = [3, 5, 2, 3, 3]

plt.bar(groups, men_means, yerr=men_std, color='red', label='Men')
plt.bar(groups, women_means, bottom=men_means, yerr=women_std, color='green', label='Women')

plt.ylabel('Scores')
plt.title('Scores by group and gender')
plt.legend()
plt.show()
