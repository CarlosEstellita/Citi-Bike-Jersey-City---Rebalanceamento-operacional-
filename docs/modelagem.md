# Modelagem dos dados

Esta página descreve **o desenho do experimento de modelagem**: qual problema o modelo
resolve, sobre que unidade de análise ele opera, quais variáveis entram, qual técnica foi
escolhida e como o resultado é avaliado.

!!! tip "Como preencher esta página"
    Nem todo objetivo exige modelo — objetivos descritivos são resolvidos na
    [análise exploratória](analise-exploratoria.md). Declare logo no início **quais**
    objetivos exigem modelagem e por quê.

    Regras práticas:

    - a **unidade de análise** vem da pergunta de negócio, não do formato da tabela; se a
      pergunta é sobre o cliente, um registro por transação faria os clientes recorrentes
      dominarem o resultado;
    - amarre cada variável ao **critério de aceite** que a pediu, e marque as que você
      acrescentou por conta própria;
    - justifique a **técnica** pelo tipo de dado (categórico, contínuo, misto, textual,
      temporal) — não pela familiaridade com a biblioteca;
    - toda métrica de avaliação vem com a **direção de leitura** (maior é melhor / menor é
      melhor) e com a ressalva de quando ela engana;
    - liste as **saídas** com caminho: modelo serializado, tabelas de resultado e figuras.

## Problema

Este projeto tem **três modelos**, um por objetivo dos [critérios de sucesso](criterios-sucesso.md)
— não um problema único. Cada um está implementado em
`notebooks/individual/<integrante>/04-modelagem.ipynb`.

| Objetivo | Unidade de análise | Técnica | Notebook |
|:-:|:---|:---|:---|
| 1. Tipologia de estações | Estação | K-means | `alisson-nobre/04-modelagem.ipynb` |
| 2. Previsão de demanda | Estação × mês × tipo de dia × hora | Regressão (random forest) | `eulidio-regadas/04-modelagem.ipynb` |
| 3. Segmentação operacional | Estação × tipo de dia × hora | DBSCAN | `carlos-estellita/04-modelagem.ipynb` |

## Unidade de análise

Cada frente usa um grão diferente — ver tabela acima. A estação (frente 1) resume o
comportamento inteiro num único registro, para decisão de capacidade; a janela (frente 3)
mantém hora e tipo de dia, porque a decisão de rebalanceamento é justamente sobre *quando*
agir; a frente 2 acrescenta o mês, para ter variação temporal suficiente para treinar e
testar um modelo.

## Variáveis

| Frente | Variáveis usadas |
|:---|:---|
| Tipologia | volume (log), % pico de dia útil, % fim de semana, proporção de assinantes, duração mediana |
| Previsão de demanda | hora e mês (codificados em seno/cosseno), tipo de dia, latitude/longitude |
| Segmentação operacional | partidas, chegadas, saldo líquido, duração mediana, proporção de assinantes |

Latitude/longitude propositalmente **não** entram como feature de agrupamento nas frentes
1 e 3 — evita que o resultado vire só um mapa de bairro em vez de um perfil de
comportamento.

### Pré-processamento

Padronização (média 0, desvio 1) antes de qualquer cálculo de distância, nas frentes 1 e 3.
Codificação cíclica de hora e mês na frente 2, para que 23h fique perto de 0h em vez de nos
extremos opostos.

??? note "Transformações que costumam entrar aqui"
    - agrupamento de categorias raras em `Outros`, para que o modelo não gaste capacidade
      descrevendo ruído;
    - decisão sobre ausência: virar categoria própria, ser imputada ou excluir a linha;
    - transformação de escala em contagens com cauda longa (`log1p`, padronização);
    - codificação de categóricas, coerente com a técnica escolhida;
    - balanceamento, quando a classe de interesse é rara.

## Técnica

K-means (frente 1) porque a pergunta é "quantos tipos existem" — o número de grupos é
escolhido pela silhueta, não fixado a priori. DBSCAN (frente 3) porque o desequilíbrio
extremo, que é o sinal mais importante, aparece como grupo pequeno e denso — algo que
K-means tende a diluir dentro de um grupo maior. Random forest (frente 2) porque a relação
entre calendário/localização e demanda não é linear, e o modelo dá importância de variável
de graça.

```mermaid
flowchart LR
    A["entrada<br/>variáveis"] --> B["etapa 1<br/>transformação"]
    B --> C["etapa 2<br/>modelo"]
    C --> D["etapa 3<br/>caracterização do resultado"]
```

Todas as três frentes ajustam o modelo sobre a base completa do seu grão (nenhuma amostra),
já que os agregados (por estação, ou por estação/mês/tipo de dia/hora) já são pequenos o
bastante para caber em memória.

## Avaliação do modelo

| Métrica | Leitura |
|:---|:---|
| Silhueta (frentes 1 e 3) | Maior é melhor; mede separação entre grupos |
| MAE / RMSE (frente 2) | Menor é melhor; erro de previsão em partidas |
| R² (frente 2) | Maior é melhor; variância explicada |

Frentes 1 e 3: varredura de hiperparâmetro (k de 2 a 8; eps do DBSCAN pelo cotovelo),
escolhido pela maior silhueta entre os que atendem aos critérios técnicos — ou, quando
nenhum atende a todos, pela maior silhueta simplesmente, registrando isso na avaliação.
Frente 2: divisão temporal treino/teste (não aleatória), comparada sempre contra o
baseline de média histórica.

!!! warning "Ressalva de métrica"
    Use um bloco como este para registrar quando uma métrica engana no seu contexto — por
    exemplo, acurácia com classes desbalanceadas, ou índices de separação em espaços
    derivados de variáveis categóricas. Diga qual é o critério de desempate.

## Interpretação do resultado

Grupos das frentes 1 e 3 são nomeados por regra programática a partir das próprias médias
(ex.: maior `pct_pico_util` vira "hub de commuters"), não escolhidos à mão — ver
`04-modelagem.ipynb` de cada um. A importância de variável da frente 2 aponta que
latitude/longitude pesam mais que hora ou mês na previsão — ver detalhe no
relatório final (`reports/relatorio-final/relatorio-final.pdf`).

## Saídas

| Arquivo | Conteúdo |
|:---|:---|
| `data/processed/<integrante>/*.csv` | Tabelas preparadas (perfil de estação, janelas, partidas por período) |
| `reports/tables/04-modelagem/<integrante>/*.csv` | Resultados de cada modelo (perfil de cluster, métricas) |
| `reports/figures/04-modelagem/<integrante>/*.png` | Figuras de cada modelo (PCA, mapas, importância de variável) |
