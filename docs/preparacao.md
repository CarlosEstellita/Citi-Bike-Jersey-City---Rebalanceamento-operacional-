# Preparação dos dados

Esta página descreve **o que foi feito com os dados** entre a origem e a análise: como eles
são materializados, que regras de limpeza foram aplicadas e como a transformação é
conferida.

!!! tip "Como preencher esta página"
    Preencha em par com [Entendimento dos dados](entendimento-dados.md): lá ficam os achados
    de qualidade, aqui ficam as decisões tomadas a respeito deles.

    Regras práticas:

    - separe os dados em **camadas** e trate a camada bruta como imutável — reprocessar deve
      sempre partir dela, nunca de um arquivo editado à mão;
    - toda regra de limpeza vem acompanhada do **motivo**; regra sem motivo é removida na
      primeira refatoração e o problema volta;
    - a carga precisa ser **idempotente**: reexecutar não pode duplicar dado nem exigir
      recomeçar do zero;
    - registre as **conferências** que provam que a transformação não perdeu nem inventou
      dado — é o que permite confiar nos números depois;
    - decisão sobre outlier é decisão de negócio, não de código: declare se o extremo é
      legítimo e o que foi feito com ele.

## Arquitetura em camadas

```mermaid
flowchart TD
    A["Origem<br/>formato e volume"] -->|"módulo de ingestão"| B
    B["data/raw<br/>cópia imutável"] -->|"módulo de preparação"| C
    C["data/processed/base curada<br/>colunas selecionadas e limpas"] --> D
    D["data/processed/agregados<br/>um por objetivo"]
```

| Camada | Diretório | Papel |
|:---|:---|:---|
| Bruta | `data/raw` | cópia imutável da origem |
| Curada | `data/processed/<base curada>` | colunas selecionadas, tipadas e limpas |
| Agregada | `data/processed/<agregados>` | um agregado por objetivo de negócio |

## Materialização da camada bruta

Cada arquivo mensal (`.zip`) é baixado e extraído sem alteração, um por um, em
`data/raw/citibike/` — a granularidade da origem é preservada, sem agregação nesta etapa.

```
data/raw/citibike/JC-201509-citibike-tripdata.csv.zip
data/raw/citibike/JC-201509-citibike-tripdata.csv
```

Idempotente: um arquivo já baixado com o tamanho que a fonte declara é pulado (ver
`src/data/citibike.py::baixar_arquivos`), então reexecutar não duplica download nem
tráfego de rede.

!!! note "Decisão técnica (opcional)"
    Use um bloco como este para registrar uma escolha de implementação não óbvia —
    ordenação, compressão, particionamento, uso de memória — e o motivo dela.

## Regras de limpeza

Implementadas no `03-preparacao-dados.ipynb` de cada integrante, aplicadas num único passe
em blocos pela base (sem carregar tudo em memória).

| # | Regra | Motivo |
|:-:|:---|:---|
| 1 | Descartar duração fora de [60s, 24h] | Abaixo de 60s é viagem de teste; acima de 24h é bicicleta não devolvida |
| 2 | Descartar coordenada zerada | Sentinela de estação sem posição registrada |
| 3 | Harmonizar `member_casual` (`Subscriber`→`member`, `Customer`→`casual`) | Dois vocabulários para o mesmo conceito, na mesma coluna |
| 4 | Consolidar estação pelo nome mais frequente | A mesma estação física tem vários ids ao longo dos anos |

??? note "Regras que costumam aparecer aqui"
    - seleção das colunas que sustentam os objetivos, para reduzir uma tabela larga a um
      conjunto navegável;
    - normalização de texto (`trim`, caixa, acentuação) — sem isso a mesma categoria vira
      várias;
    - conversão de sentinelas em `NULL`, com as exceções deliberadas declaradas;
    - `coalesce` nas métricas, para que somas não virem nulo;
    - renomeação de rótulos longos, para que gráficos e tabelas fiquem legíveis;
    - derivação de colunas novas a partir das existentes.

O dicionário de dados (`references/dicionario-dados.md`) descreve a base unificada, campo
bruto de origem para cada uma das 19 colunas — as três preparações partem dele em vez de
redocumentar as colunas.

## Conferências

Validações executadas antes de seguir para a análise:

- **contagem de linhas** — cada notebook confere que o total pós-agregação bate com o
  total de linhas usadas (ex.: partidas da referência = soma das duas metades temporais);
- **métricas** — soma de partidas/chegadas entre tabelas de referência e metades;
- **perfil de qualidade** — herdado do dicionário (`references/dicionario-dados.csv`), não
  recalculado por preparação.

## Agregados

Um agregado por objetivo de negócio, no grão que cada frente precisa.

| Agregado | Objetivo | Grão |
|:---|:-:|:---|
| Perfil por estação | 1 | Estação |
| Partidas por estação/mês/tipo de dia/hora | 2 | Estação × mês × tipo de dia × hora |
| Janela de operação | 3 | Estação × tipo de dia × hora |

A coluna **Objetivo** referencia a numeração dos [critérios de sucesso](criterios-sucesso.md).

## Tratamento de outliers

Os valores implausíveis (duração negativa/extrema, coordenada zerada) são removidos antes
da agregação — não são legítimos, são erro de coleta. Dentro do que sobra, usa-se mediana
em vez de média para duração, porque a cauda longa de viagens legítimas mas atípicas
distorceria a média.

## Reprodução

```bash
# comandos que refazem cada camada
uv run invoke ingestao      # data/raw
uv run invoke preparacao    # data/processed
```
