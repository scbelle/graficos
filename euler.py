import matplotlib.pyplot as plt
import numpy as np
from sympy import totient, isprime

n_values = np.arange(1, 101) # Valores de 1-100
phi_values = [totient(n) for n in n_values] 

primes_n = [n for n in n_values if isprime(n)]
primes_phi = [phi_values[n-1] for n in primes_n]

non_primes_n = [n for n in n_values if not isprime(n)]
non_primes_phi = [phi_values[n-1] for n in non_primes_n]

fig, ax = plt.subplots(figsize=(10, 6), facecolor='white')

ax.scatter(non_primes_n, non_primes_phi, color='midnightblue', alpha=0.6, 
           edgecolors='black', linewidth=0.5, s=35, label='Números Compostos')

ax.scatter(primes_n, primes_phi, color='red', edgecolors='darkred', 
           linewidth=1, s=45, zorder=5, label='Números Primos (p)')

ax.plot(n_values, n_values - 1, color='gray', linestyle=':', linewidth=1.5, 
        zorder=2, label='Reta y = x - 1 (ϕ(p) = p - 1)')

ax.set_title('Função Totiente de Euler para n $\leq$ 100', 
             fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('n', fontsize=12, fontweight='bold', style='italic')
ax.set_ylabel('ϕ(n)', fontsize=12, fontweight='bold', style='italic')

ax.grid(True, linestyle='--', color='lightgray', alpha=0.7)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#333333')
ax.spines['bottom'].set_color('#333333')

ax.legend(loc='upper left', fontsize=10, frameon=True, edgecolor='lightgray')

plt.tight_layout()
plt.show()