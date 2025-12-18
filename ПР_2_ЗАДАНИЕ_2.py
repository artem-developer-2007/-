import numpy as np
import matplotlib.pyplot as plt

# Диапазон x1
x1 = np.linspace(0, 5, 400)

# Ограничения
# 1) x1 + x2 <= 4 → x2 <= 4 - x1
x2_1 = 4 - x1

# 2) 6x1 + 2x2 >= 6 → делим на 2: 3x1 + x2 >= 3 → x2 >= 3 - 3x1
x2_2 = 3 - 3*x1

# 3) x1 + 5x2 >= 5 → x2 >= (5 - x1) / 5
x2_3 = (5 - x1) / 5

# Неотрицательность x1 >= 0, x2 >= 0 уже учтена в linspace и fill_between

# Визуализация
plt.figure(figsize=(8, 6))

# Граничные линии
plt.plot(x1, x2_1, label=r'$x_1 + x_2 = 4$', color='blue')
plt.plot(x1, x2_2, label=r'$3x_1 + x_2 = 3$', color='red')
plt.plot(x1, x2_3, label=r'$x_1 + 5x_2 = 5$', color='green')

# Оси
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)

# Закраска области
# Область должна удовлетворять:
# x2 <= 4 - x1 (верхняя граница)
# x2 >= max(3 - 3x1, (5 - x1)/5, 0) (нижняя граница)

# Нижняя граница: максимум из трёх условий
x2_min = np.maximum(x2_2, x2_3)  # из условий ≥
x2_min = np.maximum(x2_min, 0)   # и x2 >= 0

# Верхняя граница
x2_max = x2_1

# Заполняем, где нижняя граница <= верхней
mask = x2_min <= x2_max
plt.fill_between(x1[mask], x2_min[mask], x2_max[mask], alpha=0.3, color='gray', label='Область допустимых решений')

# Вершины области (рассчитанные ранее)
vertices = [
    (5/7, 6/7),      # A: пересечение 3x1 + x2 = 3 и x1 + 5x2 = 5
    (3.75, 0.25),    # E: пересечение x1 + x2 = 4 и x1 + 5x2 = 5
    (0, 4)           # G: пересечение x1 + x2 = 4 и x1 = 0
]

# Отмечаем вершины
for v in vertices:
    plt.plot(v[0], v[1], 'ro', markersize=8)
    plt.text(v[0] + 0.1, v[1] + 0.1, f'({v[0]:.2f}, {v[1]:.2f})', fontsize=10)

# Настройки
plt.xlim([-0.5, 5])
plt.ylim([-0.5, 5])
plt.xlabel('$x_1$')
plt.ylabel('$x_2$')
plt.title('Область допустимых решений системы неравенств')
plt.legend()
plt.grid(True)
plt.show()

# Вывод координат вершин
print("Вершины области:")
for i, (x, y) in enumerate(vertices, 1):
    print(f"Вершина {i}: ({x:.3f}, {y:.3f})")