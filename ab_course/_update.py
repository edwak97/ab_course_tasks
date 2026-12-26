import json

nb_path = "ab_course/Homework_modul_1.ipynb"

c_imports = '''# импорты
import math

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy.optimize import brentq
'''

c_data = '''# исходные данные
p1 = 0.35
p2 = 0.40
alpha = 0.05
beta = 0.20
power = 1 - beta
delta = abs(p2 - p1)

print("=" * 50)
print("АНАЛИЗ ДВУХ БИНАРНЫХ ВЫБОРОК (С НЕРАВНЫМИ РАЗМЕРАМИ)")
print("=" * 50)
print()
print(f"Вероятность в группе 1: {p1}")
print(f"Вероятность в группе 2: {p2}")
print(f"Уровень значимости (p-value): {alpha}")
print(f"Мощность теста: {power}")
print("-" * 50)
'''

c_task1 = '''# Задание 1. Минимальный размер выборки (равные группы)
p_bar = (p1 + p2) / 2
z_a = stats.norm.ppf(1 - alpha / 2)
z_b = stats.norm.ppf(power)

# формула из задания:
# n = (z_a*sqrt(2*p_bar*(1-p_bar)) + z_b*sqrt(p1*(1-p1)+p2*(1-p2)))**2 / delta**2
def _power(m):
    se0 = math.sqrt(2 * p_bar * (1 - p_bar) / m)
    se1 = math.sqrt(p1 * (1 - p1) / m + p2 * (1 - p2) / m)
    crit = z_a * se0
    return 1 - (stats.norm.cdf((crit - delta) / se1) - stats.norm.cdf((-crit - delta) / se1))

n = math.ceil(brentq(lambda m: _power(m) - power, 1, 1e6))

print("1. МИНИМАЛЬНЫЙ РАЗМЕР ВЫБОРКИ (РАВНЫЕ ГРУППЫ):")
print()
print(f"   n\u2081 = n\u2082 = {n} элементов в каждой группе")
print()
'''

c_task2 = '''# Задание 2. Преобразование распределений через ЦПТ

# равные выборки
mu1 = p1
sigma1 = math.sqrt(p1 * (1 - p1) / n)
mu2 = p2
sigma2 = math.sqrt(p2 * (1 - p2) / n)

# неравные выборки (соотношение 1:10)
n1 = int((z_a + z_b) ** 2 * p_bar * (1 - p_bar) / delta ** 2)
n2 = 10 * n1
mu1n = p1
sigma1n = math.sqrt(p1 * (1 - p1) / n1)
mu2n = p2
sigma2n = math.sqrt(p2 * (1 - p2) / n2)

print("2. ПРЕОБРАЗОВАНИЕ ЧЕРЕЗ ЦПТ:")
print()
print(f"   РАВНЫЕ ВЫБОРКИ (n={n}):")
print()
print(f"      Группа 1: N(\u03bc={mu1:.4f}, \u03c3={sigma1:.4f})")
print(f"      Группа 2: N(\u03bc={mu2:.4f}, \u03c3={sigma2:.4f})")
print()
print(f"   НЕРАВНЫЕ ВЫБОРКИ (n\u2081={n1}, n\u2082={n2}):")
print()
print(f"      Группа 1: N(\u03bc={mu1n:.4f}, \u03c3={sigma1n:.4f})")
print(f"      Группа 2: N(\u03bc={mu2n:.4f}, \u03c3={sigma2n:.4f})")
print()
'''

c_task4 = '''# Задание 4. Доверительные интервалы (95%)

# равные выборки
se1_eq = math.sqrt(p1 * (1 - p1) / n)
se2_eq = math.sqrt(p2 * (1 - p2) / n)
ci1_eq = (p1 - z_a * se1_eq, p1 + z_a * se1_eq)
ci2_eq = (p2 - z_a * se2_eq, p2 + z_a * se2_eq)

# неравные выборки
se1_un = math.sqrt(p1 * (1 - p1) / n1)
se2_un = math.sqrt(p2 * (1 - p2) / n2)
ci1_un = (p1 - z_a * se1_un, p1 + z_a * se1_un)
ci2_un = (p2 - z_a * se2_un, p2 + z_a * se2_un)

print("4. ДОВЕРИТЕЛЬНЫЕ ИНТЕРВАЛЫ (уровень доверия 0.95):")
print()
print("   РАВНЫЕ ВЫБОРКИ:")
print()
print(f"      Группа 1: [{ci1_eq[0]:.4f}, {ci1_eq[1]:.4f}] (ширина: {ci1_eq[1] - ci1_eq[0]:.4f})")
print(f"      Группа 2: [{ci2_eq[0]:.4f}, {ci2_eq[1]:.4f}] (ширина: {ci2_eq[1] - ci2_eq[0]:.4f})")
print()
print("   НЕРАВНЫЕ ВЫБОРКИ:")
print()
print(f"      Группа 1: [{ci1_un[0]:.4f}, {ci1_un[1]:.4f}] (ширина: {ci1_un[1] - ci1_un[0]:.4f})")
print(f"      Группа 2: [{ci2_un[0]:.4f}, {ci2_un[1]:.4f}] (ширина: {ci2_un[1] - ci2_un[0]:.4f})")
'''

with open(nb_path, encoding="utf-8") as f:
    nb = json.load(f)

code_cells = [c for c in nb["cells"] if c.get("cell_type") == "code"]
assert len(code_cells) == 6, f"expected 6 code cells, got {len(code_cells)}"

# код графиков берём из существующей ячейки, чтобы сохранить корректное экранирование
plot_src = "".join(code_cells[4]["source"])
plot_src = plot_src.replace("#Задание 3. Визуализация распределений и ошибок",
                            "# Задание 3. Визуализация распределений и ошибок")
plot_src = plot_src.replace(
    "fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))",
    'print("3. Двусторонняя альтернатива")\nprint()\nfig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))')
plot_src = plot_src.replace(
    "fig2, (ax3, ax4) = plt.subplots(1, 2, figsize=(16, 6))",
    'print()\nprint("Односторонняя альтернатива")\nprint()\nfig2, (ax3, ax4) = plt.subplots(1, 2, figsize=(16, 6))')
plot_src = plot_src.replace("Выборка 1: N(", "Группа 1: N(")
plot_src = plot_src.replace("Выборка 2: N(", "Группа 2: N(")

new_sources = [c_imports, c_data, c_task1, c_task2, plot_src, c_task4]

for cell, src in zip(code_cells, new_sources):
    cell["source"] = src.splitlines(keepends=True)
    cell["outputs"] = []
    cell["execution_count"] = None

with open(nb_path, "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)
    f.write("\n")

print("updated")
