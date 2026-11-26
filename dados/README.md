# Dados

## `posicoes_jtwp_cop30.csv`: codificação das posições

Fonte: anotações de observação participante da autora nas sessões informais do JTWP (SBSTA 63/SBI 63), Blue Zone da COP30, Belém, 11 a 14 de novembro de 2025. As anotações são paráfrases das intervenções, não transcrições literais. Quando a fala é feita em nome de um bloco, a posição é atribuída ao país que falou.

| Coluna | Descrição | Valores |
| --- | --- | --- |
| `iso3` | Código ISO 3166-1 alfa-3 | |
| `pais` | Nome do país | |
| `mecanismo` | Posição sobre novos arranjos institucionais / mecanismo de transição justa | `a favor`, `cético`, `contra`, vazio = sem posição registrada |
| `cbam` | Posição sobre o CBAM e medidas comerciais unilaterais | `contra`, `defende`, vazio |
| `saida_fosseis` | Posição sobre a linguagem de *transitioning away from fossil fuels* | `a favor`, `resiste`, vazio |
| `anexo_I` | Parte do Anexo I da UNFCCC | `1` = sim, `0` = não |

Casos ambíguos: o Catar é codificado como cético, conforme sua intervenção de 11/11 em nome do Grupo Árabe; o Malawi foi excluído por não ter expressado posição sobre o mecanismo. Fiji e Ilhas Marshall não têm ICE calculado e ficam fora do cruzamento.

## `brutos/`: Atlas of Economic Complexity (Harvard Growth Lab)

Fonte: [atlas.hks.harvard.edu](https://atlas.hks.harvard.edu/), seção de downloads de dados, classificação HS92.

- `growth_proj_eci_rankings.csv`: o arquivo é baixado na seção de downloads; é usada a coluna `eci_hs92` do ano de 2024.
- `hs92_country_product_year_2.csv` (exportações por país e capítulo HS de 2 dígitos): **não versionado**, por ter cerca de 38 MB. O arquivo é baixado na mesma seção e salvo nesta pasta.

## `processados/amostra.csv`

Gerado por `codigo/01_montar_amostra.py`. Acrescenta às posições:

| Coluna | Descrição |
| --- | --- |
| `eci`, `eci_rank` | Índice de Complexidade Econômica e posição no ranking, 2024 |
| `combustiveis_pct` | Participação do capítulo HS 27 (combustíveis minerais) no total exportado, 2024 |
| `cbam_pct` | Participação dos capítulos HS 72, 73, 76 e 31 (ferro e aço, obras de aço, alumínio, fertilizantes) no total exportado, 2024 |
