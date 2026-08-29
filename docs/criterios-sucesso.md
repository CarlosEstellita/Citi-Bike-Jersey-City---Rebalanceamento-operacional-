# Critérios de sucesso

O sucesso do projeto é dado à completude dos objetivos de negócio definidos a seguir. Cada
objetivo está descrito no formato de história de usuário (**Como** / **Quero** / **Para** /
**Objetivo**), acompanhado dos respectivos critérios de aceite.

!!! tip "Como preencher esta página"
    A estrutura abaixo é um ponto de partida: replique o bloco de objetivo quantas vezes
    forem necessárias e substitua os textos em destaque pelos do seu projeto.

    Regras práticas:

    - um objetivo por necessidade de negócio, com **um solicitante identificável**;
    - de 2 a 4 critérios de aceite por objetivo, cada um **verificável** (dá para dizer
      "sim" ou "não" ao final);
    - a **entrega** aponta o artefato concreto (notebook, tabela, figura, relatório);
    - critérios que dependem de dado indisponível ficam desmarcados e vão para a seção de
      pendências, em vez de serem reescritos para caber no que existe.

## Visão geral

| # | Objetivo de negócio | Solicitante (papel) | Entrega principal |
|:-:|:---|:---|:---|
| 1 | Tipologia de estações | Planejamento de capacidade | `notebooks/individual/alisson-nobre/` |
| 2 | Previsão de demanda | Reabastecimento | `notebooks/individual/eulidio-regadas/` |
| 3 | Segmentação operacional | Rebalanceamento diário | `notebooks/individual/carlos-estellita/` |

---

## 1. Tipologia de estações

???+ success "Tipologia de estações"
    **Como** responsável por planejamento de capacidade<br>
    **Quero** uma tipologia das estações por padrão real de uso<br>
    **Para** decidir onde ampliar capacidade e quais estações avaliar para desativação<br>
    **Objetivo** substituir a avaliação caso a caso por um agrupamento sistemático

    **Critérios de aceite:**

    - [x] Perfil calculado para todas as estações com volume mínimo no período de referência
    - [ ] Entre 3 e 6 grupos identificados — obteve-se 2 (silhueta bem acima do mínimo, mas
      fora do intervalo esperado)
    - [x] Tipologia estável entre duas metades temporais independentes

    **Entrega:** `notebooks/individual/alisson-nobre/04-modelagem.ipynb` e `05-avaliacao.ipynb`

## 2. Previsão de demanda

???+ success "Previsão de demanda"
    **Como** responsável por reabastecimento<br>
    **Quero** estimar partidas por estação, tipo de dia e hora<br>
    **Para** planejar reposição antes do pico, não depois<br>
    **Objetivo** substituir o reabastecimento reativo por um proativo

    **Critérios de aceite:**

    - [ ] MAE do modelo pelo menos 20% menor que o baseline (média histórica) — não
      atendido; o modelo não superou o baseline
    - [x] R² ≥ 0,5 no conjunto de teste

    **Entrega:** `notebooks/individual/eulidio-regadas/04-modelagem.ipynb` e `05-avaliacao.ipynb`

    !!! warning "Ressalva"
        A média histórica por estação/hora já é competitiva com o modelo — achado
        registrado como está, sem forçar um resultado melhor. Ver `05-avaliacao.ipynb`.

## 3. Segmentação operacional

???+ success "Segmentação operacional"
    **Como** responsável pelo rebalanceamento diário<br>
    **Quero** agrupar janelas de operação (estação, tipo de dia, hora) em protocolos<br>
    **Para** orientar a equipe de campo sem decisão caso a caso<br>
    **Objetivo** reduzir o número de janelas em saldo extremo

    **Critérios de aceite:**

    - [x] Entre 3 e 5 grupos (excluindo ruído)
    - [x] Silhueta média ≥ 0,25
    - [ ] Nenhum grupo com menos de 5% das janelas — os dois grupos de maior saldo líquido
      somam só 0,4%
    - [x] Ruído do DBSCAN entre 2% e 15%

    **Entrega:** `notebooks/individual/carlos-estellita/04-modelagem.ipynb` e `05-avaliacao.ipynb`

---

## Consolidado dos critérios de aceite

| Objetivo | Critérios de aceite | Atendidos | Observação |
|:---|:-:|:-:|:---|
| 1. Tipologia de estações | 3 | 2 | Número de grupos ficou abaixo do esperado |
| 2. Previsão de demanda | 2 | 1 | Modelo não superou o baseline |
| 3. Segmentação operacional | 4 | 3 | Grupos de maior saldo são pequenos demais |
| **Total** | **9** | **6** | |

## Pendências de dados

| # | Pendência | Destrava |
|:-:|:---|:---|
| 1 | Dado de clima e calendário de eventos | Melhoraria a previsão de demanda (frente 2) |
| 2 | Observação do sistema após implantação de um protocolo | Único jeito de medir o critério de sucesso do negócio (redução de janelas em saldo extremo) |

!!! info "Fonte"
    Critérios definidos pela própria equipe em cada canvas individual
    (`notebooks/individual/<integrante>/01-canvas-perguntas.md`) — não há documento de
    abertura externo, por se tratar de projeto acadêmico.
