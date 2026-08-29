# 01 — Canvas do problema e perguntas orientadas a dados

**Entrega individual — CRISP-DM fase 1 — entendimento do negócio** · Citi Bike Jersey City

Integrante: **Eulidio Regadas**

---

## Canvas do problema

### 1. Contexto de negócio

O Citi Bike Jersey City opera desde 2015 com estações fixas. Hoje a operação reabastece
estações "no olho" — o time de campo percebe que uma estação está vazia e age depois. Não
existe uma estimativa prévia de quantas bicicletas cada estação vai precisar em cada hora.

### 2. A dor

Sem previsão, o reabastecimento é sempre reativo: a equipe chega depois que o usuário já
perdeu a bicicleta no horário de pico. Planejar rota de caminhão com antecedência exige
saber, com alguma margem, quanto cada estação vai movimentar antes de o dia começar.

### 3. Objetivo de negócio

Estimar quantas partidas esperar em cada estação, por hora e tipo de dia, com erro menor do
que simplesmente usar a média histórica daquela janela. Não precisa ser perfeito — precisa
ser melhor que "chutar pela média" o suficiente pra valer a pena planejar em cima disso.

### 4. Critério de sucesso do negócio

Reduzir o número de chamados de "estação vazia no pico" registrados pela operação, usando a
previsão pra antecipar reposição. É uma medida indireta: a base tem viagens, não registros de
chamado — esse critério só é observável depois que a previsão for usada de verdade.

### 5. Meta de mineração

Treinar um modelo de regressão que estime o número de partidas de uma estação numa
combinação (mês, tipo de dia, hora), usando localização e padrão temporal como entrada.
Comparar sempre contra um baseline simples — a média histórica da mesma janela — pra saber
se o modelo realmente agrega algo.

### 6. Critério de sucesso técnico

Erro médio absoluto (MAE) pelo menos 20% menor que o baseline; R² de pelo menos 0,5 no
período de teste; erro não pode estar concentrado em poucas estações a ponto do modelo ser
inútil pra maioria da rede.

### 7. Entidade de análise

Cada linha é uma combinação (estação, mês, tipo de dia, hora) com o total de partidas
observado ali. Diferente da janela do Carlos (que já é estação × tipo de dia × hora): aqui
o mês entra como dimensão própria, porque é isso que dá variação suficiente pra treinar e
testar um modelo em períodos diferentes.

### 8. Fonte e volume

Mesma base unificada do projeto (`citibike_jc_unified.csv`), recortada num período de
referência de 12 meses — os mesmos usados no restante do trabalho — pra manter os números
comparáveis entre as análises da equipe.

### 9. Perguntas orientadas a dados

Cinco perguntas na seção seguinte.

### 10. Restrições e riscos

Não tem dado de clima, feriado ou evento especial na base — o modelo só enxerga padrão de
calendário e localização, então vai errar mais em dias atípicos. Estações novas ou de uso
raríssimo têm pouco histórico pra aprender em cima. E treinar/testar em períodos diferentes
do ano assume que o padrão de uso não muda demais de um semestre pro outro, o que nem
sempre é verdade (sazonalidade, chegada de bicicletas elétricas, etc.).

### 11. Ação esperada

A previsão alimenta o planejamento de rota do time de rebalanceamento: estações com alta
previsão de partidas pela manhã entram na rota de reposição da madrugada, antes do pico.

---

## Perguntas orientadas a dados

1. **Um modelo de regressão treinado em estação, mês, tipo de dia e hora prevê partidas com
   erro menor que o baseline (média histórica da mesma janela)?**
   Se não bater o baseline, não vale a pena usar o modelo — a média já resolve.

2. **Quais variáveis mais pesam na previsão?**
   Direciona onde investir esforço de coleta de dado depois (por exemplo, se hora pesa mais
   que localização, calendário importa mais que a estação em si).

3. **O erro se concentra em algumas estações, ou é parecido pra rede toda?**
   Se o erro for concentrado, a previsão só é confiável pra parte da rede — importante saber
   antes de usar em produção.

4. **A previsão generaliza pra um período fora da amostra de treino?**
   Testo em meses que o modelo nunca viu, não só nos mesmos dados do treino.

5. **Qual o ganho real do modelo sobre só usar a média histórica?**
   Quantifica se vale a pena manter um modelo em vez de uma conta simples.
