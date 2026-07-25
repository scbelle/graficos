import numpy as np
import matplotlib.pyplot as plt

v1 = np.array([1, 0])
v2 = np.array([0.5, 0.866]) 

pontos_x = []
pontos_y = []

for i in range(-10, 10):
    for j in range(-10, 10):
        ponto = i * v1 + j * v2
        pontos_x.append(ponto[0])
        pontos_y.append(ponto[1])

fig, ax = plt.subplots(figsize=(9, 6))

ax.scatter(pontos_x, pontos_y, facecolors='none', edgecolors='black', s=50, linewidth=1.5, zorder=2)

p_As = 2 * v1 + 3 * v2 

ax.annotate('', xy=p_As, xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color='purple', lw=3), zorder=3)

ax.text(p_As[0] + 0.15, p_As[1] - 0.2, 'A·s', color='purple', fontsize=16, fontweight='bold')

vetor_e = np.array([-0.3, 0.4])
ponto_t = p_As + vetor_e

ax.scatter(ponto_t[0], ponto_t[1], facecolors='none', edgecolors='blue', s=60, linewidth=2.5, zorder=4)

ax.text(ponto_t[0] - 0.2, ponto_t[1] + 0.15, 't', color='blue', fontsize=18, fontweight='bold', style='italic')

ax.plot([p_As[0], ponto_t[0]], [p_As[1], ponto_t[1]], color='red', linestyle=':', lw=2.5, zorder=3)

ax.text((p_As[0] + ponto_t[0])/2 + 0.1, (p_As[1] + ponto_t[1])/2, 'e', color='red', fontsize=16, fontweight='bold')

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.spines['left'].set_visible(False)

ax.set_xticks([])
ax.set_yticks([])

ax.annotate('', xy=(6.5, 0), xytext=(-6.5, 0), arrowprops=dict(arrowstyle='->', color='black', lw=1), zorder=1)
ax.annotate('', xy=(0, 5.5), xytext=(0, -2.5), arrowprops=dict(arrowstyle='->', color='black', lw=1), zorder=1)

ax.text(6.6, -0.3, 'x', fontsize=14, style='italic')
ax.text(-0.4, 5.6, 'y', fontsize=14, style='italic')

plt.title('t = A⋅s + e (mod q)', fontsize=15, fontweight='bold', pad=15)

ax.set_xlim(-6, 7)
ax.set_ylim(-2, 6)
ax.set_aspect('equal')

plt.show()