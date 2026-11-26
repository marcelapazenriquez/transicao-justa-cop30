"""Monta a amostra: posições no JTWP (COP30) + ICE e pauta exportadora (Atlas, 2024).

Entradas:
  dados/posicoes_jtwp_cop30.csv            codificação das falas (ver dados/README.md)
  dados/brutos/growth_proj_eci_rankings.csv Atlas of Economic Complexity
  dados/brutos/hs92_country_product_year_2.csv Atlas (não versionado: baixar, ver dados/README.md)
Saída:
  dados/processados/amostra.csv

Uso: python codigo/01_montar_amostra.py   (a partir da raiz do repositório)
"""
import pandas as pd

ANO = 2024
COMBUSTIVEIS = [27]           # HS 27: combustíveis minerais
CBAM = [72, 73, 76, 31]       # ferro e aço, obras de aço, alumínio, fertilizantes

pos = pd.read_csv("dados/posicoes_jtwp_cop30.csv")
eci = pd.read_csv("dados/brutos/growth_proj_eci_rankings.csv")
prod = pd.read_csv("dados/brutos/hs92_country_product_year_2.csv")

eci = eci[eci.year == ANO].set_index("country_iso3_code")
prod = prod[prod.year == ANO]
total = prod.groupby("country_iso3_code").export_value.sum()


def participacao(capitulos):
    v = prod[prod.product_hs92_code.isin(capitulos)].groupby("country_iso3_code").export_value.sum()
    return v.reindex(total.index).fillna(0) / total * 100


pos["eci"] = pos.iso3.map(eci.eci_hs92)
pos["eci_rank"] = pos.iso3.map(eci.eci_rank_hs92)
pos["combustiveis_pct"] = pos.iso3.map(participacao(COMBUSTIVEIS))
pos["cbam_pct"] = pos.iso3.map(participacao(CBAM))

pos.sort_values("eci", ascending=False).to_csv("dados/processados/amostra.csv", index=False)
print(pos.sort_values("eci", ascending=False).round(2).to_string(index=False))
