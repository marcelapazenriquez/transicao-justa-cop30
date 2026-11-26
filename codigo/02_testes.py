"""Testes não paramétricos sobre a amostra.

Mann-Whitney: compara a distribuição de uma variável numérica (ICE, peso dos
combustíveis) entre dois grupos de posição.
Exato de Fisher: associação entre posição e uma variável binária (Anexo I;
ICE acima da mediana), adequado a tabelas 2x2 com contagens pequenas.

Uso: python codigo/02_testes.py   (depois de 01_montar_amostra.py)
"""
import pandas as pd
from scipy.stats import fisher_exact, mannwhitneyu, spearmanr

d = pd.read_csv("dados/processados/amostra.csv")
d["contra"] = d.mecanismo.isin(["contra", "cético"]).astype(int)

m = d[d.mecanismo.notna() & d.eci.notna()]
print(f"Países com posição sobre o mecanismo e ICE: {len(m)}\n")

print("Mecanismo: ICE dos contrários/céticos vs. favoráveis")
print("  medianas:", m.groupby("contra").eci.median().round(2).to_dict())
print("  Mann-Whitney (unilateral):", mannwhitneyu(m[m.contra == 1].eci, m[m.contra == 0].eci, alternative="greater"))
print("Mecanismo: peso dos combustíveis")
print("  Mann-Whitney:", mannwhitneyu(m[m.contra == 1].combustiveis_pct, m[m.contra == 0].combustiveis_pct))

print("\nMecanismo x Anexo I")
t = pd.crosstab(m.anexo_I, m.contra)
print(t)
print("  Fisher:", fisher_exact(t.values))

alto = (m.eci > m.eci.median()).astype(int)
t = pd.crosstab(alto, m.contra)
print("\nMecanismo x ICE acima da mediana")
print(t)
print("  Fisher:", fisher_exact(t.values))

f = d[d.saida_fosseis.notna()]
print("\nSaída dos fósseis: peso dos combustíveis (resiste vs. a favor)")
print("  medianas:", f.groupby("saida_fosseis").combustiveis_pct.median().round(1).to_dict())
print("  Mann-Whitney (unilateral):", mannwhitneyu(f[f.saida_fosseis == "resiste"].combustiveis_pct,
                                                    f[f.saida_fosseis == "a favor"].combustiveis_pct, alternative="greater"))

c = d[d.eci.notna()]
print("\nCorrelação de Spearman ICE x Anexo I:", spearmanr(c.eci, c.anexo_I))
