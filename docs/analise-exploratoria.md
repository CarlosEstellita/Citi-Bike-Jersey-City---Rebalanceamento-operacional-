# Análise exploratória

Esta página resume **o desenho** da análise exploratória: quais notebooks existem, o que cada
um responde e as decisões metodológicas que valem para todos. Os resultados em si ficam nas
figuras de `reports/figures/` e nas tabelas de `data/processed/`.

!!! tip "Como preencher esta página"
    Preencha depois de [Entendimento dos dados](entendimento-dados.md): a EDA parte dos
    achados de qualidade registrados lá.

    Regras práticas:

    - um notebook por **objetivo de negócio**, não por técnica — assim dá para rastrear cada
      entrega até o critério de aceite que ela atende;
    - a página descreve o **desenho**, não os resultados; achado que interessa ao negócio vai
      para a página do objetivo correspondente;
    - toda decisão que muda a leitura de um gráfico (percentual × volume, média × mediana,
      como tratar ausência) fica registrada em **Escolhas metodológicas** — é o que impede a
      discussão de recomeçar do zero a cada revisão;
    - se os notebooks são commitados sem saída (`nbstripout`), então **toda figura e tabela
      relevante precisa ser persistida em disco**, ou o resultado se perde.

## Mapa dos notebooks

| Notebook | Objetivo | Recorte | Saída principal |
|:---|:-:|:---|:---|
| `notebooks/02-analise-exploratoria-equipe.ipynb` | 1, 2, 3 | Base inteira (6,8M viagens) | Figuras e tabelas compartilhadas pela equipe |

A coluna **Objetivo** referencia a numeração dos [critérios de sucesso](criterios-sucesso.md).
Há uma única EDA, compartilhada pelas três frentes — evita reperfilar a mesma base três
vezes.

## Desenho da EDA

Roteiro aplicado sobre a base unificada inteira: preenchimento por coluna, distribuição de
duração e tipo de usuário/bicicleta, padrão de uso por hora e tipo de dia, evolução mensal,
correlação entre variáveis numéricas e corredores origem→destino mais frequentes.

| Seção | Técnica | O que responde |
|:---|:---|:---|
| Valores ausentes | &lt;como a ausência é medida&gt; | a ausência é aleatória ou estrutural? |
| Univariada | &lt;técnica&gt; | como cada variável se distribui? |
| Outliers | &lt;critério de corte&gt; | há valor implausível? |
| Bivariada | &lt;medida de associação&gt; | quais variáveis andam juntas? |
| Multivariada | &lt;técnica de redução ou associação&gt; | que estrutura existe no conjunto? |
| Temporal | &lt;como a evolução é medida&gt; | o comportamento mudou ao longo do tempo? |

![](imagens/eda-steps.png)

### Escolhas metodológicas

Cada item declara **a decisão** e **o motivo** — o motivo é o que evita que a decisão seja
revertida por engano depois.

??? note "Decisões que costumam entrar aqui"
    - **percentual × volume** ao comparar grupos de tamanhos muito diferentes: valor
      absoluto mede tamanho, não comportamento;
    - **como tratar a ausência**: calcular sobre a base com informação e reportar o
      percentual ausente, em vez de descartar linhas ou tratar a sentinela como categoria;
    - **associação em vez de contagem cruzada**: a tabela de contingência bruta é dominada
      pelas categorias grandes;
    - **média × mediana** quando existe cauda longa legítima;
    - **amostragem** em cálculos de custo quadrático, quando a leitura comparativa não muda.

- **Amostragem para os gráficos de distribuição bruta** (histograma, boxplot) — ~400 mil
  linhas (5,9% da base), porque plotar 6,8 milhões de pontos não muda a leitura e é lento.
  Agregados exatos (contagens, médias) usam a base inteira, sem amostrar.
- **Recorte de plausibilidade na duração** (0 a 3h no histograma) — a cauda extrema já é
  tratada como achado de qualidade, não como parte da distribuição típica.
- **Preenchimento como % da base, não contagem absoluta** — colunas do esquema antigo e
  novo têm bases de comparação de tamanhos muito diferentes.

## Reprodução

```bash
# comando que executa os notebooks na ordem
uv run invoke notebooks
```

Os notebooks são versionados sem saída (`nbstripout`, ver `.pre-commit-config.yaml`); as
figuras e tabelas ficam em `reports/figures/analise-exploratoria/` e
`reports/tables/analise-exploratoria/`, além de uma cópia das figuras em
`docs/imagens/evidencias/analise-exploratoria/` para o site.

## Dados por trás de cada gráfico

Boa prática: exportar a tabela-fonte de cada figura no mesmo momento em que a figura é
gravada, de modo que o dado não tenha como divergir do gráfico.

`src/utils/io.py` (`salvar_figura`) grava a figura e a tabela-fonte juntas — CSV com
separador `;` e decimal `,` — sempre que um notebook chama essa função, em vez de deixar a
exportação como passo manual separado.
