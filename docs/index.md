# Citi Bike Jersey City — Rebalanceamento operacional

## Introdução

Projeto de ciência de dados sobre o sistema de bicicletas compartilhadas Citi Bike Jersey
City. O objetivo é apoiar decisões de rebalanceamento — a redistribuição de bicicletas
entre estações — a partir do histórico de viagens, em vez de depender só da intuição da
equipe de campo. O trabalho está detalhado no relatório final (`reports/relatorio-final/relatorio-final.pdf`).

## Dados do projeto

Histórico público de viagens do Citi Bike Jersey City, de setembro de 2015 a julho de
2026 — ver [Fonte dos dados](fonte-dados.md).

### Levantamento inicial

!!! info "Tipo do projeto"
    - [x] Análise exploratória
    - [x] Modelo preditivo
    - [ ] Modelo de classificação
    - [x] Modelo de agrupamento
    - [ ] Detecção de anomalias

### Nível de acesso

!!! warning "Confidencialidade"
    - [x] Público
    - [ ] Interno (toda a organização)
    - [ ] Restrito (apenas a área requisitante)

### Objetivos de negócio

!!! quote ""
    Reduzir o número de estações que ficam vazias ou saturadas ao longo do dia, trocando o
    rebalanceamento reativo por um processo orientado a dados.

## Sobre o projeto

Projeto acadêmico, conduzido em CRISP-DM — não há solicitante externo; a própria equipe
assume o papel de área de negócio e de equipe técnica.

### Histórico do documento

| Data       | Versão | Descrição                   | Autor         |
| :--------- | :----- | :-------------------------- | :------------ |
| 29/08/2026 | 1.0    | Versão inicial do documento | Equipe do projeto |

### Dados da equipe

| Nome              | Papel no projeto                                    |
| :---------------- | :---------------------------------------------------- |
| Carlos Estellita   | Segmentação operacional (janelas de rebalanceamento) |
| Eulidio Regadas    | Previsão de demanda por estação e horário            |
| Alisson Nobre      | Tipologia de estações por padrão de uso              |

Cada integrante conduziu seu próprio ciclo de preparação, modelagem e avaliação — ver
[Metodologia](metodologia.md).
