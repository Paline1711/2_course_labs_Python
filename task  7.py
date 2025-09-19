import numpy as np
import matplotlib.pyplot as plt

# Сетка точек
n = 100  # число точек по каждой оси
x = np.linspace(-5, 5, n)
y = np.linspace(-5, 5, n)
X, Y = np.meshgrid(x, y)

# Находим Z
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R)

# Фигура и оси
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

# Создание поверхности
surf = ax.plot_surface(
    X, Y, Z,
    cmap='viridis',
    edgecolor='none',
    antialiased=True
)

# Легенда значений z
fig.colorbar(surf, shrink=0.5, aspect=10, label='z = sin(√(x² + y²))')

# Подписи осей
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

# Заголовок
ax.set_title('3D-график z = sin(√(x² + y²))')

plt.show()