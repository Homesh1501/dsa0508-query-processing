import matplotlib.pyplot as plt

languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity = [22.2, 17.6, 8.8, 8, 7.7, 6.7]

plt.barh(languages, popularity, color='green')
plt.xlabel('Popularity')
plt.ylabel('Languages')
plt.title('Popularity of Programming Language')
plt.grid(which='major', linestyle='-', linewidth='0.5', color='red')
plt.show()
