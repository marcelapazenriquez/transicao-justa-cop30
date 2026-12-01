# Quem paga a transição? Estrutura produtiva e posições sobre transição justa na COP30

Artigo em desenvolvimento para a disciplina de Economia da Energia (Mestrado em Economia, UFF).

**Autora:** Marcela Paz da Silva Enriquez

## Pergunta

As posições dos países sobre o mecanismo de transição justa, o CBAM e a saída dos combustíveis fósseis, nas negociações do Programa de Trabalho sobre Transição Justa (JTWP) da COP30, em Belém, refletem sua estrutura produtiva?

**Hipótese:** a posição sobre o mecanismo e o CBAM acompanha a complexidade econômica e a clivagem Norte-Sul; a resistência à saída dos fósseis acompanha a dependência das exportações de combustíveis.

## Resultados preliminares

- Todos os contrários ao mecanismo com ICE disponível pertencem ao Anexo I; 18 de 19 países fora dele apoiaram (Fisher, p < 0,001).
- O ICE mediano dos contrários ou céticos é 0,78, contra 0,23 dos favoráveis (Mann-Whitney, p = 0,009). Dentro do grupo fora do Anexo I, o ICE não distingue posições.
- Os países que resistiram à saída dos fósseis têm mediana de 49,5% das exportações em combustíveis, contra 9,7% dos que a defenderam (Mann-Whitney, p = 0,09).

Com cerca de 30 países, os resultados são exploratórios e descritivos.

## Desdobramentos na COP31 (Antalya, nov/2026)

O programa de trabalho foi estendido por três anos, mas o mecanismo de transição justa foi adiado: suas funções serão discutidas em Bonn (jun/2027), para adoção na COP32, na Etiópia. A disputa central repetiu a de Belém (mecanismo como espaço de diálogo, defendido por UE, Noruega e Reino Unido, ou com recursos para implementar, defendido pelo G77 e China), e a decisão de capa caiu por não mencionar os combustíveis fósseis. Fonte: [Carbon Brief](https://www.carbonbrief.org/cop31-key-outcomes-agreed-at-the-un-climate-talks-in-antalya).

## Estrutura do repositório

| Pasta | Conteúdo |
| --- | --- |
| `proposta/` | Proposta de artigo (LaTeX e PDF) |
| `apresentacao/` | Apresentação em Beamer (LaTeX e PDF), atualizada com a COP31, e roteiro de fala |
| `dados/` | Codificação das posições, dados do Atlas e amostra processada (ver `dados/README.md`) |
| `codigo/` | Scripts em Python que montam a amostra e rodam os testes |

## Como reproduzir

```bash
pip install -r requirements.txt
# baixar hs92_country_product_year_2.csv (ver dados/README.md) para dados/brutos/
python codigo/01_montar_amostra.py
python codigo/02_testes.py
```

Os arquivos `.tex` compilam no Overleaf com pdfLaTeX, sem arquivos adicionais: o gráfico da apresentação é desenhado em pgfplots com os dados embutidos.

## Referências principais

- BIELSCHOWSKY, R. (Org.). *Cinquenta anos de pensamento na CEPAL*. Rio de Janeiro: Record, 2000.
- DAHL, C. A. *International Energy Markets*. 2. ed. Tulsa: PennWell, 2015.
- HIDALGO, C. A.; HAUSMANN, R. The building blocks of economic complexity. *PNAS*, v. 106, n. 26, 2009.
- PINTO JUNIOR, H. Q. (Org.) et al. *Economia da Energia*. Rio de Janeiro: Elsevier, 2016.
- UNFCCC. *Informal notes on the UAE just transition work programme*. Versões de 25/6/2025 e 14/11/2025.
- YERGIN, D. *The New Map: Energy, Climate, and the Clash of Nations*. Nova York: Penguin Press, 2020.
