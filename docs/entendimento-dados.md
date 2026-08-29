# Entendimento dos dados

Esta página responde a três perguntas sobre o conjunto de dados: **o que existe**, **em que
qualidade** e **o que isso impede ou permite** dentro dos objetivos do projeto.

!!! tip "Como preencher esta página"
    Preencha depois de [Fonte dos dados](fonte-dados.md) e antes de
    [Preparação dos dados](preparacao.md): aqui você descreve o que encontrou, lá você
    descreve o que fez a respeito.

    Regras práticas:

    - descreva o **grão** antes de qualquer outra coisa — quase todo erro de análise nasce
      de somar coisas em grãos diferentes;
    - agrupe as colunas por **dimensão de negócio**, não em ordem alfabética: é assim que
      quem conhece o negócio procura;
    - confronte os dados com os [critérios de sucesso](criterios-sucesso.md) e diga, para
      cada requisito, se ele está **atendido, parcial ou inviável**;
    - registre cada achado de qualidade com a **consequência para a análise**, não apenas a
      constatação ("a coluna X tem 30% de nulo" → "por isso a distribuição de X é calculada
      sobre a base com informação");
    - o que não puder ser resolvido com dado disponível vira **limitação declarada**, não
      um objetivo silenciosamente reduzido.

## Dados iniciais

Base unificada a partir de 131 extrações mensais do Citi Bike System Data (ver
[Fonte dos dados](fonte-dados.md)). A apuração desta página vem de
`notebooks/00-dicionario-dados.ipynb`.

## Descrição dos dados

### Grão

Cada linha é uma **viagem individual** (`ride_id` no esquema novo; sem identificador único
no esquema antigo).

A tabela é achatada: embute a dimensão de estação (origem e destino, com nome e
coordenadas), a dimensão de tempo (início e fim) e a dimensão de usuário
(tipo/assinatura) — três dimensões de negócio numa única linha de viagem.

### Grupos de colunas

| Dimensão | Exemplos de colunas |
|:---|:---|
| Estação | `start_station_id`, `start_station_name`, `end_station_id`, `end_station_name`, `start_lat`, `start_lng` |
| Tempo | `started_at`, `ended_at`, `source_month` |
| Usuário | `member_casual`, `birth_year` (legado), `gender` (legado) |
| Bicicleta | `bike_id` (legado), `rideable_type` (esquema novo) |
| Métricas | `trip_duration_sec` |

### Cobertura frente aos critérios de sucesso

| Requisito | Situação |
|:---|:---|
| Estação, horário e tipo de usuário para as três frentes | **atendida** — presentes em quase toda a base |
| Dado externo (clima, eventos) para melhorar a previsão de demanda | **inviável** — não existe na fonte |
| Observação pós-implantação, para o critério de sucesso do negócio | **inviável** — depende de deploy real, fora do escopo do projeto |

## Qualidade dos dados

### Valores sentinela

Muitos sistemas de origem não gravam nulo: a ausência de informação vira uma categoria de
texto ou um código negativo. Sem tratamento, essas sentinelas aparecem nas distribuições
como se fossem valores reais.

| Sentinela | Significado |
|:---|:---|
| `start_lat`/`start_lng`/`end_lat`/`end_lng` = 0 | Estação sem coordenada registrada, não uma posição real |
| `trip_duration_sec` < 0 ou > 24h | Erro de relógio ou bicicleta não devolvida |
| `gender` = 0 (esquema antigo) | Não informado — categoria legítima, preservada nas tabelas do dicionário |

As regras de filtro estão implementadas em cada `03-preparacao-dados.ipynb` (não no
dicionário, que só mede e reporta, sem descartar nada).

### Achados que mudam a análise

Registre aqui o que foi descoberto na exploração e que **altera alguma decisão** adiante.

??? note "O que costuma aparecer nesta seção"
    - **coluna quase certa**: existem duas colunas parecidas e a informação útil está na
      menos óbvia;
    - **sujeira de formatação**: espaços de preenchimento, caixa inconsistente ou acentuação
      que fragmentam a mesma categoria em várias;
    - **preenchimento descontínuo**: a coluna deixa de ser alimentada em parte da série;
    - **ausência estrutural, não aleatória**: o campo falta justamente em um subconjunto
      (um canal, um período, um tipo de cliente) — descartar essas linhas enviesa o retrato;
    - **valores extremos legítimos**: outliers que são reais e não podem ser removidos de
      somas, mas distorcem médias.

1. **`member_casual` tem dois vocabulários** (`Subscriber`/`Customer` no esquema antigo,
   `member`/`casual` no novo) para o mesmo conceito — as três frentes harmonizam antes de
   qualquer agregação por proporção de assinantes.
2. **A mesma estação física tem vários identificadores** ao longo dos 11 anos (recadastro).
   Sem consolidar por nome, a mesma estação vira registros diferentes — todas as três
   preparações fazem essa consolidação.
3. **Ausência estrutural, não aleatória** — `ride_id`/`rideable_type` só existem a partir de
   fevereiro de 2021; `bike_id`/`birth_year`/`gender` só até janeiro de 2021. Qualquer
   recorte que atravesse essa virada precisa decidir o que fazer com essas colunas.

## Dimensões-chave

A dimensão que exigiu tratamento próprio nas três frentes é a **estação canônica** — não
existe na origem, é derivada mapeando cada `station_id` observado ao identificador mais
frequente associado ao mesmo nome de estação.

| Valor | Descrição | Regra de derivação |
|:---|:---|:---|
| `estacao_canonica` | Identificador único por estação física | Id mais frequente associado ao nome, olhando origem e destino juntos |
| `tipo_dia` | "útil" ou "fim de semana" | Derivado do dia da semana de `started_at` |

## Limitações

- **Sem dado externo** (clima, feriado, evento) — afeta principalmente a previsão de
  demanda (frente 2), que não consegue explicar a variação que sobra além do padrão de
  calendário.
- **Período de referência de 12 meses**, frente aos 11 anos de histórico disponível —
  mudanças na frota (bicicletas elétricas) e na malha de estações não são capturadas.
- **Sem registro de manutenção/indisponibilidade de doca** — uma estação "vazia" nos dados
  pode ser falta real de bicicleta ou estação temporariamente fora de operação; a base não
  distingue os dois casos.
