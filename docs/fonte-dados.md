# Fonte de dados

Esta página descreve **de onde vêm os dados** do projeto: a origem, como ela está
organizada, qual é o grão de cada registro e como a carga é reproduzida.

!!! tip "Como preencher esta página"
    Substitua os textos em destaque pelos do seu projeto. Preencha antes de começar a
    análise — quem chega depois no repositório lê esta página primeiro.

    Regras práticas:

    - descreva a origem de forma que **outra pessoa consiga acessá-la** (sistema, caminho,
      credencial necessária), sem expor segredos ou caminhos com dados pessoais;
    - registre o **grão** em uma frase: "cada linha é um(a) …";
    - anote **volumetria e período**, que são o que dimensiona todo o resto do projeto;
    - liste as **métricas aditivas** separadamente das dimensões — são elas que podem ser
      somadas com segurança;
    - deixe a seção de reprodução com os comandos reais, testados.

## Origem

[Citi Bike System Data](https://citibikenyc.com/system-data), recorte de Jersey City
(prefixo `JC-`), publicado mensalmente pela Lyft Bikes and Scooters em bucket público
(`https://s3.amazonaws.com/tripdata/`). Dado público, sem credencial necessária.

```
https://s3.amazonaws.com/tripdata/  (bucket S3 público)
```

O caminho da base já unificada pode ser sobrescrito pela variável de ambiente
`CITIBIKE_JC_DATA_PATH`.

!!! warning "Dados sensíveis"
    Não versione caminhos que contenham nome de usuário, token ou host interno
    identificável. Prefira um placeholder aqui e o valor real em um `.env` fora do git.

### Extração vigente

A base cobre setembro de 2015 a julho de 2026, com dois esquemas de cabeçalho: um antigo
(até janeiro de 2021, em duas grafias) e um novo (a partir de fevereiro de 2021 — sem
`bike_id`, `birth_year` nem `gender`, mas com `ride_id` e `rideable_type`). Ambos são
unificados num esquema único de 19 colunas — ver `src/data/citibike.py`.

| Coluna | Conteúdo |
|:---|:---|
| `ride_id` / `rideable_type` | Só existem no esquema novo |
| `bike_id` / `birth_year` / `gender` | Só existem no esquema antigo |
| `started_at`, `ended_at`, `trip_duration_sec`, estações, `member_casual` | Presentes em praticamente toda a base |

## Organização da origem

Um arquivo `.zip` por mês, sem partições — cada arquivo contém um CSV com todas as viagens
daquele mês.

```
tripdata/ (bucket S3)
├── JC-201509-citibike-tripdata.csv.zip
├── JC-201510-citibike-tripdata.csv.zip
└── ... (131 arquivos, um por mês)
```

| Característica | Valor |
|:---|---:|
| Arquivos | 131 |
| Registros (unificados) | 6.799.804 |
| Colunas (unificadas) | 19 |
| Volume unificado | ~1,6 GB |
| Período | 2015-09 a 2026-07 |

## Grão e conteúdo

Cada linha é uma **viagem individual** (par de estação/horário de partida e chegada; sem
identificador único no esquema antigo, `ride_id` no esquema novo).

Dimensões: estação de origem e destino (id, nome, coordenadas), horário (partida e
chegada), tipo de bicicleta (esquema novo) e tipo de usuário. A tabela é desnormalizada —
nome e coordenadas de estação se repetem a cada viagem.

A métrica aditiva é:

| Métrica | Descrição |
|:---|:---|
| `trip_duration_sec` | Duração da viagem, em segundos |

## Fluxo de dados no projeto

```mermaid
flowchart LR
    A["Origem<br/>formato e volume"] --> B["data/raw<br/>o que é materializado"]
    B --> C["data/processed/base curada<br/>colunas curadas"]
    C --> D["data/processed/agregados<br/>um por objetivo"]
    D --> E["notebooks<br/>figuras, tabelas e relatórios"]
```

A carga é feita por `src/data/citibike.py` (`baixar_arquivos` e `unificar_base`), acionada
pelas tasks `uv run invoke ingestao` e `uv run invoke preparacao`. É idempotente: arquivos
já baixados não são rebaixados, e a base unificada é reescrita do zero a cada execução, sem
acumular duplicata.

## Fontes complementares

Não há fonte complementar — as três análises da equipe partem todas da mesma base
unificada.

## Reprodução

```bash
# comandos que refazem a carga do zero
uv run invoke ingestao
uv run invoke preparacao
```
