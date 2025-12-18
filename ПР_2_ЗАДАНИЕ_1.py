import numpy as np
import matplotlib.pyplot as plt

# Диапазон x1
x1 = np.linspace(0, 5, 400)

# Ограничения
# 1) x1 + x2 <= 5  →  x2 <= 5 - x1
x2_1 = 5 - x1
# 2) 3x1 - x2 <= 3  →  x2 >= 3x1 - 3
x2_2 = 3*x1 - 3

# Неотрицательность x2 >= 0

# Визуализация
plt.figure(figsize=(8, 6))
plt.plot(x1, x2_1, label=r'$x_1 + x_2 \leq 5$', color='blue')
plt.plot(x1, x2_2, label=r'$3x_1 - x_2 \leq 3$', color='red')
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)

# Закраска области
# Область: x2 <= 5-x1, x2 >= 3x1-3, x2 >= 0
x2_min = np.maximum(0, 3*x1 - 3)  # нижняя граница
x2_max = 5 - x1                   # верхняя граница
# Заполняем, где нижняя граница <= верхней
mask = x2_min <= x2_max
plt.fill_between(x1[mask], x2_min[mask], x2_max[mask], alpha=0.3, color='gray', label='Область допустимых решений')

# Настройки
plt.xlim([0, 5])
plt.ylim([0, 6])
plt.xlabel('$x_1$')
plt.ylabel('$x_2$')
plt.title('Область допустимых решений')
plt.legend()
plt.grid(True)
plt.show()