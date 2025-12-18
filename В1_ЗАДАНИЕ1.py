import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Коэффициенты (при x3 = 0)
# Уравнения границ:
x1 = np.linspace(0, 50, 500)

# Витамины: 2x1 + 3x2 = 0.087
x2_vit = (0.087 - 2 * x1) / 3

# Белки: 50x1 + 70x2 = 2000
x2_prot = (2000 - 50 * x1) / 70

# Кальций: 10x1 + 6x2 = 210
x2_calc = (210 - 10 * x1) / 6

# DataFrame для удобства
df = pd.DataFrame({
    'x1': x1,
    'x2_vit': x2_vit,
    'x2_prot': x2_prot,
    'x2_calc': x2_calc
})

# Построение
plt.figure(figsize=(10, 6))

# Границы
plt.plot(df['x1'], df['x2_vit'], label='Витамины: 2x1 + 3x2 = 0.087', color='green', linewidth=2)
plt.plot(df['x1'], df['x2_prot'], label='Белки: 50x1 + 70x2 = 2000', color='blue')
plt.plot(df['x1'], df['x2_calc'], label='Кальций: 10x1 + 6x2 = 210', color='red')

# Область, где выполняются ВСЕ ограничения (для x3=0)
# Условия: x2 >= x2_prot, x2 >= x2_calc, x2 = x2_vit (строго)
# Но строгое равенство по витаминам даёт одну линию, поэтому ОДР — только точки на зелёной линии,
# которые лежат выше синей и красной линий.

# Найдём пересечение зелёной линии с условиями >=
# Проверим, где x2_vit >= x2_prot и x2_vit >= x2_calc
mask = (df['x2_vit'] >= df['x2_prot']) & (df['x2_vit'] >= df['x2_calc']) & (df['x2_vit'] >= 0)
plt.scatter(df[mask]['x1'], df[mask]['x2_vit'], color='orange', s=20, label='Допустимые точки (x3=0)')

# Оформление
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.xlim([0, 50])
plt.ylim([-10, 100])
plt.xlabel('x1 (сено, кг)')
plt.ylabel('x2 (силос, кг)')
plt.title('График ограничений (при x3 = 0)')
plt.legend()
plt.grid(True)
plt.show()