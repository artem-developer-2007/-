import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import linprog

# Данные задачи
# x1 - чулки, x2 - носки

# Целевая функция (максимизация прибыли)
# Z = 10*x1 + 4*x2 -> max
c = [-10, -4]  # Коэффициенты с минусом для минимизации

# Ограничения (умноженные на 100 для удобства)
# 0.02x1 + 0.01x2 ≤ 60  -> 2x1 + x2 ≤ 6000
# 0.03x1 + 0.01x2 ≤ 70  -> 3x1 + x2 ≤ 7000
# 0.03x1 + 0.02x2 ≤ 100 -> 3x1 + 2x2 ≤ 10000
A_ub = [
    [2, 1],    # Участок 1
    [3, 1],    # Участок 2
    [3, 2]     # Участок 3
]
b_ub = [6000, 7000, 10000]

# Границы переменных
x_bounds = [(0, None), (0, None)]

# Решение задачи линейного программирования
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=x_bounds, method='highs')

print("РЕШЕНИЕ ЗАДАЧИ ОПТИМИЗАЦИИ")
print("=" * 50)
print(f"Оптимальное количество чулок (x1): {result.x[0]:.2f} пар")
print(f"Оптимальное количество носков (x2): {result.x[1]:.2f} пар")
print(f"Максимальная прибыль: {-result.fun:.2f} руб.")
print()

# Визуализация области допустимых решений
plt.figure(figsize=(12, 10))

# Диапазон x1 для графиков
x1_vals = np.linspace(0, 3500, 500)

# Ограничения (в исходном масштабе)
# 1) 2x1 + x2 ≤ 6000 -> x2 ≤ 6000 - 2x1
x2_line1 = 6000 - 2*x1_vals

# 2) 3x1 + x2 ≤ 7000 -> x2 ≤ 7000 - 3x1
x2_line2 = 7000 - 3*x1_vals

# 3) 3x1 + 2x2 ≤ 10000 -> x2 ≤ (10000 - 3x1)/2
x2_line3 = (10000 - 3*x1_vals) / 2

# Построение линий ограничений
plt.plot(x1_vals, x2_line1, label=r'$2x_1 + x_2 = 6000$ (Участок 1)', color='blue', linewidth=2)
plt.plot(x1_vals, x2_line2, label=r'$3x_1 + x_2 = 7000$ (Участок 2)', color='red', linewidth=2)
plt.plot(x1_vals, x2_line3, label=r'$3x_1 + 2x_2 = 10000$ (Участок 3)', color='green', linewidth=2)

# Оси
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)

# Закраска области допустимых решений
# Область должна удовлетворять: x2 ≤ min(6000-2x1, 7000-3x1, (10000-3x1)/2)
x2_max1 = 6000 - 2*x1_vals
x2_max2 = 7000 - 3*x1_vals
x2_max3 = (10000 - 3*x1_vals) / 2

# Верхняя граница - минимум из трёх ограничений
x2_upper = np.minimum(x2_max1, x2_max2)
x2_upper = np.minimum(x2_upper, x2_max3)

# Нижняя граница - ось OX (x2 >= 0)
x2_lower = np.zeros_like(x1_vals)

# Заполняем область
mask = x2_upper >= x2_lower
plt.fill_between(x1_vals[mask], x2_lower[mask], x2_upper[mask], 
                 alpha=0.3, color='lightblue', label='Область допустимых решений')

# Находим вершины области
vertices = []

# 1. Пересечение осей с ограничениями
# с осью x2 (x1=0)
x1_0 = 0
x2_from_line1 = 6000
x2_from_line2 = 7000
x2_from_line3 = 5000
x2_min_axis = min(x2_from_line1, x2_from_line2, x2_from_line3)
vertices.append((x1_0, x2_min_axis))  # (0, 5000)

# с осью x1 (x2=0)
x2_0 = 0
x1_from_line1 = 3000
x1_from_line2 = 7000/3
x1_from_line3 = 10000/3
x1_min_axis = min(x1_from_line1, x1_from_line2, x1_from_line3)
vertices.append((x1_min_axis, x2_0))  # (7000/3 ≈ 2333.33, 0)

# 2. Пересечение ограничений
# Участок 1 и Участок 2
A = np.array([[2, 1], [3, 1]])
b = np.array([6000, 7000])
try:
    sol = np.linalg.solve(A, b)
    if sol[0] >= 0 and sol[1] >= 0:
        vertices.append(tuple(sol))  # (1000, 4000)
except:
    pass

# Участок 1 и Участок 3
A = np.array([[2, 1], [3, 2]])
b = np.array([6000, 10000])
try:
    sol = np.linalg.solve(A, b)
    if sol[0] >= 0 and sol[1] >= 0:
        vertices.append(tuple(sol))  # (2000, 2000)
except:
    pass

# Участок 2 и Участок 3
A = np.array([[3, 1], [3, 2]])
b = np.array([7000, 10000])
try:
    sol = np.linalg.solve(A, b)
    if sol[0] >= 0 and sol[1] >= 0:
        vertices.append(tuple(sol))  # (1333.33, 3000)
except:
    pass

# Фильтруем вершины, которые действительно принадлежат области
def is_in_feasible_region(point):
    x1, x2 = point
    cond1 = 2*x1 + x2 <= 6000 + 1e-9
    cond2 = 3*x1 + x2 <= 7000 + 1e-9
    cond3 = 3*x1 + 2*x2 <= 10000 + 1e-9
    cond4 = x1 >= -1e-9
    cond5 = x2 >= -1e-9
    return cond1 and cond2 and cond3 and cond4 and cond5

feasible_vertices = [v for v in vertices if is_in_feasible_region(v)]
feasible_vertices = list(set([(round(v[0], 2), round(v[1], 2)) for v in feasible_vertices]))

# Отмечаем все вершины области
for i, (x, y) in enumerate(feasible_vertices):
    plt.plot(x, y, 'ro', markersize=10, zorder=5)
    plt.text(x + 50, y + 50, f'V{i+1}: ({x:.0f}, {y:.0f})', 
             fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))

# Отмечаем оптимальную точку
opt_point = (result.x[0], result.x[1])
plt.plot(opt_point[0], opt_point[1], 'g*', markersize=15, 
         label=f'Оптимальное решение\n({opt_point[0]:.0f}, {opt_point[1]:.0f})', zorder=10)

# Линии уровня целевой функции (изоприбыли)
profit_levels = [15000, 20000, 25000, 25333]
for level in profit_levels:
    # 10*x1 + 4*x2 = level -> x2 = (level - 10*x1)/4
    x2_profit = (level - 10*x1_vals) / 4
    plt.plot(x1_vals, x2_profit, '--', alpha=0.5, linewidth=1, 
             label=f'Прибыль = {level} руб.' if level == 25333 else "")

# Настройки графика
plt.xlim([-100, 3500])
plt.ylim([-100, 5500])
plt.xlabel('Количество чулок, пар (x₁)', fontsize=12)
plt.ylabel('Количество носков, пар (x₂)', fontsize=12)
plt.title('Оптимизация производства чулочно-носочной фирмы\nОбласть допустимых решений и оптимальная точка', 
          fontsize=14, fontweight='bold')
plt.legend(loc='upper right', fontsize=10)
plt.grid(True, alpha=0.3)

# Добавляем информацию о прибыли в вершинах
print("АНАЛИЗ ВЕРШИН ОБЛАСТИ:")
print("=" * 50)
for i, (x, y) in enumerate(feasible_vertices, 1):
    profit = 10*x + 4*y
    print(f"Вершина {i}: ({x:.0f}, {y:.0f})")
    print(f"  Чулки: {x:.0f} пар, Носки: {y:.0f} пар")
    print(f"  Прибыль: {profit:.2f} руб.")
    print(f"  Ограничения: У1={2*x+y:.0f}/6000, У2={3*x+y:.0f}/7000, У3={3*x+2*y:.0f}/10000")
    print()

plt.tight_layout()
plt.show()

# Дополнительный анализ
print("ДОПОЛНИТЕЛЬНЫЙ АНАЛИЗ:")
print("=" * 50)
print("Использование ресурсов при оптимальном плане:")
print(f"Участок 1: {2*result.x[0] + result.x[1]:.0f} / 6000 ч ({100*(2*result.x[0] + result.x[1])/6000:.1f}%)")
print(f"Участок 2: {3*result.x[0] + result.x[1]:.0f} / 7000 ч ({100*(3*result.x[0] + result.x[1])/7000:.1f}%)")
print(f"Участок 3: {3*result.x[0] + 2*result.x[1]:.0f} / 10000 ч ({100*(3*result.x[0] + 2*result.x[1])/10000:.1f}%)")