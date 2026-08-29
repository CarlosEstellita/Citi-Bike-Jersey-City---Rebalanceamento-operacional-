# Avaliação dos resultados

Enquanto a avaliação feita em [Modelagem dos dados](modelagem.md) é **técnica**, esta página
olha para o **projeto como um todo**: os resultados atendem aos objetivos de negócio, o
processo foi conduzido corretamente, e o que fazer em seguida.

!!! tip "Como preencher esta página"
    Esta é a fase em que o projeto é confrontado com o que prometeu. Preencha com os
    [critérios de sucesso](criterios-sucesso.md) abertos ao lado.

    Regras práticas:

    - avalie **critério a critério**, não em bloco: "o projeto foi bem" não é avaliação;
    - critério não atendido é registrado como **não atendido**, com a causa — reescrever o
      critério para caber no resultado é a forma mais comum de um projeto falhar em
      silêncio;
    - separe o que falhou por **limitação de dado** do que falhou por **decisão de
      condução** — as ações são diferentes;
    - a revisão de processo é sobre o **como**, e vale mesmo quando tudo deu certo;
    - termine com uma decisão explícita: implantar, iterar ou encerrar.

## Confronto com os critérios de aceite

Cada critério de aceite comparado com o que foi efetivamente entregue — detalhe completo em
cada `05-avaliacao.ipynb` e no relatório final (`reports/relatorio-final/relatorio-final.pdf`).

| Objetivo | Critério de aceite | Situação | Evidência |
|:---|:---|:---|:---|
| 1 | Entre 3 e 6 grupos de estação | não atendido (k=2) | `alisson-nobre/05-avaliacao.ipynb` |
| 1 | Silhueta ≥ 0,3 e nenhum grupo < 5% | atendido | idem |
| 2 | MAE 20% menor que o baseline | não atendido | `eulidio-regadas/05-avaliacao.ipynb` |
| 2 | R² ≥ 0,5 | atendido | idem |
| 3 | 3 a 5 grupos, silhueta ≥ 0,25, ruído 2–15% | atendido | `carlos-estellita/05-avaliacao.ipynb` |
| 3 | Nenhum grupo < 5% das janelas | não atendido | idem |

6 de 9 critérios técnicos foram atendidos. Os três que não foram têm uma leitura em comum:
a estrutura real dos dados é mais simples e mais concentrada do que os critérios assumiram
a priori — não é falha de execução, é o que os dados mostraram.

### Critérios não atendidos

| Critério | Causa | Natureza |
|:---|:---|:---|
| Número de grupos (frentes 1 e 3) | A estrutura real tem menos regimes distintos do que o esperado | mudança de escopo — critério redefinido pelo achado, não pelo dado faltando |
| MAE do modelo de previsão | A média histórica já captura o sinal previsível disponível | restrição técnica — falta variável (clima, eventos) que explicaria o resto |

Destravar o critério de MAE depende de conseguir dado externo de clima/eventos. Os
critérios de número de grupos não têm "destrave" — são achados sobre os dados, não algo a
resolver com mais dado ou mais tempo.

## Revisão do processo

Retrospectiva da condução, independente do resultado.

- **O que funcionou** — reportar critério não atendido como não atendido, sem reinterpretar
  para caber no resultado; e testar cada notebook de ponta a ponta antes de considerá-lo
  pronto, o que pegou vários bugs reais antes de virarem resultado errado.
- **O que atrasou** — dois dos três integrantes tiveram problema técnico e não conseguiram
  concluir a própria preparação/modelagem/avaliação (A3-A5) a tempo.
- **O que foi esquecido** — a documentação deste site (`docs/`) ficou para o fim, depois de
  notebooks, aplicação e relatório final já prontos.

??? note "Perguntas que ajudam nesta revisão"
    - alguma conclusão está apoiada em dado que não foi conferido?
    - as decisões metodológicas relevantes ficaram registradas, ou só existem na cabeça de
      quem executou?
    - alguém que não participou consegue reproduzir os resultados a partir do repositório?
    - o tratamento de dados pessoais e sigilosos foi adequado em todas as etapas?

## Próximas etapas

Decisão sobre o destino do projeto, com base nas duas seções anteriores.

!!! info "Decisão"
    - [x] **Implantar** — seguir para [Implementação](implementacao.md)
    - [ ] **Iterar** — voltar a uma fase anterior; indique qual e por quê
    - [ ] **Encerrar** — registrar o aprendizado e não prosseguir

| Ação | Responsável | Prazo |
|:---|:---|:---|
| Buscar dado externo (clima, eventos) para a previsão de demanda | Equipe | Próxima iteração |
| Repetir tipologia e segmentação operacional num período futuro, para checar se a instabilidade encontrada se repete | Equipe | Próxima iteração |
| Medir o critério de sucesso do negócio após implantar um protocolo real | Equipe | Após deploy |
