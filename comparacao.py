import numpy as np
import matplotlib.pyplot as plt

n_values = np.arange(1, 257)

cost_classical = n_values**2
cost_ntt = n_values * np.log2(n_values)

fig, ax = plt.subplots(figsize=(8, 6), facecolor='white')

ax.plot(n_values, cost_classical, color='firebrick', linestyle='-', linewidth=2, 
        label='O(n²) - Clássico')

ax.plot(n_values, cost_ntt, color='mediumblue', linestyle='--', linewidth=2, 
        label='O(n log n) - NTT')

ax.set_xlabel('Grau do Polinômio (n)', fontsize=12, fontweight='bold')
ax.set_ylabel('Custo Computacional (Operações)', fontsize=12, fontweight='bold')
ax.set_title('Multiplicação Clássica vs. NTT (ML-KEM)', 
             fontsize=14, fontweight='bold', pad=15)

ax.grid(True, linestyle=':', color='gray', alpha=0.6)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_color('#333333')
ax.spines['left'].set_color('#333333')

ax.legend(loc='upper left', fontsize=11, frameon=True, edgecolor='lightgray')

ax.fill_between(n_values, cost_ntt, cost_classical, color='lightgray', alpha=0.2)

plt.tight_layout()
plt.show()