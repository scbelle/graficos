import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(10, 10), facecolor='white')
ax.axis('off')

COR_TEXTO = '#2C3E50'   
COR_SETA  = '#7F8C8D'   
COR_BORDA = '#D5DBDB'   

BG_AZUL    = '#EBF5FB'  
BG_ROXO    = '#F5EEF8'  
BG_AMARELO = '#FEF9E7'  
BG_VERDE   = '#EAFAF1'  
BG_LARANJA = '#FDEDEC'  
BG_VERMELHO= '#F9EBEA'  

def desenhar_bloco(x, y, texto, cor_fundo, peso_fonte='normal', tam_fonte=11):
    ax.text(x, y, texto, ha='center', va='center', 
            fontsize=tam_fonte, fontweight=peso_fonte, color=COR_TEXTO, 
            family='sans-serif', linespacing=1.6,
            bbox=dict(boxstyle='round,pad=0.8', facecolor=cor_fundo, 
                      edgecolor=COR_BORDA, lw=1.2), zorder=2)

def desenhar_losango(x, y, texto, cor_fundo):
    largura = 0.22
    altura = 0.09
    vertices = [[x, y - altura], [x + largura, y], [x, y + altura], [x - largura, y]]
    
    losango = patches.Polygon(vertices, facecolor=cor_fundo, edgecolor=COR_BORDA, lw=1.2, zorder=1)
    ax.add_patch(losango)
    
    ax.text(x, y, texto, ha='center', va='center', 
            fontsize=11, fontweight='bold', color=COR_TEXTO, 
            family='sans-serif', linespacing=1.4, zorder=2)

def desenhar_seta(x1, y1, x2, y2, estilo_conexao="arc3"):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=COR_SETA, lw=1.2, 
                                connectionstyle=estilo_conexao), zorder=0)

desenhar_bloco(0.5, 0.90, "Texto Cifrado Recebido (c)", BG_AZUL, peso_fonte='bold')
desenhar_bloco(0.5, 0.75, "Decifragem Inicial\nRecupera mensagem tentativa (m')", BG_ROXO)
desenhar_bloco(0.5, 0.60, "Reencriptação Determinística\nGera texto cifrado de verificação (c')", BG_ROXO)

desenhar_losango(0.5, 0.42, "Comparação\nEstrita\nc == c' ?", BG_AMARELO)

desenhar_bloco(0.25, 0.22, "Sucesso:\nRetorna Segredo\nCompartilhado Válido (K)", BG_VERDE)
desenhar_bloco(0.75, 0.22, "Rejeição Implícita:\nRetorna Chave\nPseudoaleatória (z)", BG_LARANJA)
desenhar_bloco(0.85, 0.58, "Vulnerabilidade SCA:\nRisco de extração de chaves através da\nmedição de características físicas do sistema,\ncomo tempo de execução e consumo de energia.", 
               BG_VERMELHO, tam_fonte=10)

desenhar_seta(0.5, 0.86, 0.5, 0.80)
desenhar_seta(0.5, 0.70, 0.5, 0.65)
desenhar_seta(0.5, 0.54, 0.5, 0.51) 
desenhar_seta(0.28, 0.42, 0.25, 0.28, estilo_conexao="angle,angleA=0,angleB=90,rad=15")
desenhar_seta(0.72, 0.42, 0.75, 0.28, estilo_conexao="angle,angleA=0,angleB=90,rad=15")

ax.text(0.22, 0.38, "Sim", ha='center', va='center', color=COR_SETA, fontsize=10, family='sans-serif')
ax.text(0.78, 0.38, "Não", ha='center', va='center', color=COR_SETA, fontsize=10, family='sans-serif')
desenhar_seta(0.85, 0.54, 0.61, 0.47, estilo_conexao="arc3,rad=-0.15")

ax.text(0.5, 1.0, "Decapsulação e Vulnerabilidade SCA", 
        ha='center', va='top', fontsize=14, fontweight='bold', color=COR_TEXTO, family='sans-serif')

ax.set_xlim(0, 1)
ax.set_ylim(0.1, 1.05)

plt.tight_layout()
plt.show()