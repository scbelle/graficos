import numpy as np
import matplotlib.pyplot as plt


n_values = np.linspace(128, 4096, 500)

y_classico = np.exp(1.9 * (n_values**(1/3)) * (np.log(n_values)**(2/3)))
y_shor = n_values**3

fig, ax = plt.subplots(figsize=(10, 6), facecolor='white')

ax.plot(n_values, y_classico, color='darkblue', linestyle='-', linewidth=2.5, 
        label='Fatoração Clássica (Subexponencial)')
ax.plot(n_values, y_shor, color='purple', linestyle='--', linewidth=2.5, 
        label='Algoritmo de Shor (Polinomial)')
ax.set_yscale('log')

n_rsa = 2048
y_classico_2048 = np.exp(1.9 * (n_rsa**(1/3)) * (np.log(n_rsa)**(2/3)))
y_shor_2048 = n_rsa**3

ax.axvline(x=n_rsa, color='gray', linestyle=':', linewidth=2, label='Chave Padrão RSA-2048')
ax.scatter([n_rsa, n_rsa], [y_classico_2048, y_shor_2048], color=['darkblue', 'purple'], 
           s=80, zorder=5, edgecolors='black')

ax.set_xlabel('Tamanho da Chave $n$ em bits', fontsize=12, fontweight='bold')
ax.set_ylabel('Número de Operações', fontsize=12, fontweight='bold')
ax.set_title('Algoritmos clássicos vs. Algoritmo de Shor', 
             fontsize=14, fontweight='bold', pad=15)
ax.grid(True, which='both', linestyle='--', color='lightgray', alpha=0.6)


ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#333333')
ax.spines['bottom'].set_color('#333333')


ax.legend(loc='center right', fontsize=10, frameon=True, edgecolor='lightgray')

plt.tight_layout()
plt.show()