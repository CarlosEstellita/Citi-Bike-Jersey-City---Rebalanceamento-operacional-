# Implementação

Um resultado só é útil quando quem decide consegue acessá-lo. Esta página descreve **como a
entrega chega ao usuário**, como ela é mantida em funcionamento e como o projeto é encerrado.

!!! tip "Como preencher esta página"
    A complexidade desta fase varia muito: pode ser um relatório recorrente, um painel, um
    arquivo publicado em rede ou um serviço em produção. Descreva o que se aplica ao seu
    caso e remova o resto.

    Regras práticas:

    - defina o **consumidor** da entrega antes do meio: quem abre, com que frequência e para
      decidir o quê;
    - descreva como a entrega é **atualizada** — entrega que só existe porque alguém rodou o
      notebook uma vez não está implantada;
    - modelo em produção **degrada**: sem plano de monitoramento, a fase de implantação está
      incompleta;
    - registre o que acontece **quando falha** — quem é avisado e qual é o comportamento
      esperado enquanto não há dado novo;
    - encerre com o relatório final e a retrospectiva, senão o aprendizado fica só no
      repositório.

## Plano de implantação

A entrega é um painel Streamlit — escolhido por ser rápido de abrir (só lê artefatos já
gerados, não recalcula nada pesado) e por reunir as três frentes num único lugar, sem
exigir que quem consulta abra notebook nenhum.

| Entrega | Consumidor | Meio | Frequência |
|:---|:---|:---|:---|
| Painel com as três análises | Equipe de operação e planejamento | Aplicação Streamlit (`uv run invoke app`) | Sob demanda |
| Relatório final | Professor/avaliação | PDF (`reports/relatorio-final/`) | Entrega única |

```mermaid
flowchart LR
    A["dado atualizado"] --> B["processamento<br/>pipeline do projeto"]
    B --> C["artefato<br/>relatório, painel ou modelo"]
    C --> D["consumidor<br/>quem decide"]
```

A atualização é manual: reexecutar `uv run invoke ingestao` e `preparacao` para trazer
meses novos, e os `03-preparacao-dados.ipynb`/`04-modelagem.ipynb` de cada frente para
recalcular. O painel em si não precisa de nada além de reabrir — lê os artefatos do disco.

## Monitoramento e manutenção

Em produção de verdade, o que precisaria de acompanhamento contínuo:

| O que monitorar | Como | Periodicidade | Ação se desviar |
|:---|:---|:---|:---|
| Volume mensal de viagens | Comparar com o mês anterior | Mensal, a cada nova extração | Investigar se é sazonalidade ou falha na ingestão |
| Estabilidade dos grupos (frentes 1 e 3) | Reexecutar a modelagem no período novo | A cada trimestre | Reavaliar se o protocolo/tipologia ainda se sustenta |
| MAE do modelo de previsão | Comparar contra o baseline no período novo | Mensal | Reconsiderar se vale manter o modelo em vez do baseline |

??? note "O que costuma ser monitorado"
    - **execução**: a carga rodou, no horário previsto, sem erro;
    - **volumetria**: o volume recebido está dentro do esperado — queda brusca costuma ser
      falha de origem, não mudança de comportamento;
    - **qualidade**: percentual de nulos e cardinalidade das dimensões-chave estáveis;
    - **desempenho do modelo**, quando houver: as métricas se mantêm em produção;
    - **desvio de distribuição**: os dados de entrada continuam parecidos com os de treino.

<span style="color:red">**Registre quem é acionado quando algo falha e qual é o
comportamento esperado enquanto o problema não é resolvido.**</span>

### Retreinamento

O modelo de previsão de demanda (frente 2) seria a reajustar por calendário, a cada
trimestre — o suficiente para capturar sazonalidade sem precisar de infraestrutura de
retreino automático. Reproduzir o treino é rodar `04-modelagem.ipynb` sobre uma nova
extração da base.

## Relatório final

| Artefato | Local |
|:---|:---|
| Relatório final | `reports/relatorio-final/relatorio-final.pdf` |
| Apresentação | Não produzida nesta entrega |

## Revisão do projeto

Retrospectiva de fechamento — o que levar para o próximo projeto.

- **O que deu certo** — três frentes com técnicas diferentes (clustering de estação,
  regressão, clustering de janela) contando uma história coerente sobre o mesmo problema,
  em vez de três variações da mesma análise.
- **O que poderia ter sido melhor** — a divisão de quem faz o quê deveria ter sido
  combinada e testada bem antes do prazo, não descoberta como problema técnico de última
  hora.
- **O que fazer diferente** — reservar tempo explícito para a documentação (`docs/`) ao
  longo do projeto, não só no fim.

Depois do encerramento, a manutenção e o acesso aos dados ficam com a equipe — os dados são
públicos e o pipeline é reproduzível a partir do repositório, sem dependência externa.
