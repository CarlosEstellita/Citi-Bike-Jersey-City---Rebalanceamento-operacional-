# 01 — Canvas do problema e perguntas orientadas a dados

**Entrega individual — CRISP-DM fase 1 — entendimento do negócio** · Citi Bike Jersey City

Integrante: **Alisson Nobre**

---

## Canvas do problema

### 1. Contexto de negócio

O Citi Bike Jersey City tem hoje mais de mil identificadores de estação cadastrados (com
duplicidade por renomeação ao longo dos anos). Planejamento de rede — onde ampliar
capacidade, onde desativar — hoje não tem um jeito sistemático de agrupar essas estações
por tipo de uso; cada uma é olhada isoladamente.

### 2. A dor

Sem uma tipologia, decisão de capacidade é caso a caso: ninguém sabe, batendo o olho, se uma
estação de baixo volume é candidata a desativação ou só está numa área residencial que usa
bicicleta de um jeito diferente de um hub perto de estação de trem. Investimento em doca
nova é decidido sem comparar estações parecidas entre si.

### 3. Objetivo de negócio

Agrupar as estações da rede em um número pequeno de perfis de uso — hub de commuters,
estação de lazer/fim de semana, uso misto, baixo uso — a partir do padrão real de viagens,
não de suposição sobre o bairro onde a estação fica.

### 4. Critério de sucesso do negócio

Cada perfil encontrado precisa ser interpretável e acionável: dar pra explicar pra alguém de
planejamento por que duas estações caíram no mesmo grupo, e o que esse grupo sugere fazer
(ampliar, manter, avaliar desativação).

### 5. Meta de mineração

Agrupar estações (não janelas de operação — esse é o recorte do Carlos) por clustering,
usando como atributos: volume total, concentração de uso no pico de dia útil, concentração
em fim de semana, proporção de assinantes e duração média das viagens. K-means, escolhendo o
número de grupos pela silhueta, com PCA de apoio pra visualizar.

### 6. Critério de sucesso técnico

Entre 3 e 6 grupos; silhueta média ≥ 0,3; nenhum grupo com menos de 5% das estações; a
tipologia precisa se repetir (mesmo perfil relativo) comparando duas metades temporais da
base.

### 7. Entidade de análise

Cada linha é uma estação canônica — bem diferente da janela do Carlos (estação × tipo de dia
× hora) e da tabela do Eulídio (estação × mês × tipo de dia × hora). Aqui o grão é só a
estação: um perfil resume o comportamento dela no período inteiro.

### 8. Fonte e volume

Mesma base unificada, mesmos 12 meses de referência do resto da equipe — só que agregados
num grão bem mais enxuto (uma linha por estação, não por combinação de tempo).

### 9. Perguntas orientadas a dados

Cinco perguntas na seção seguinte.

### 10. Restrições e riscos

O risco principal é o mesmo que o Carlos já registrou pro clustering dele: se as
coordenadas da estação entrarem como atributo do agrupamento, o resultado pode virar só um
mapa de bairro, não um perfil de comportamento. Por isso latitude/longitude ficam de fora
das features de clustering aqui — só entram depois, pra plotar o resultado no mapa. Estações
com poucos meses de operação (abertura recente, fechamento) têm perfil menos confiável.

### 11. Ação esperada

Planejamento de capacidade usa a tipologia pra decidir onde investir em mais docas (hubs
saturados) e quais estações de baixo uso avaliar pra realocação.

---

## Perguntas orientadas a dados

1. **Quantos perfis de estação emergem** ao descrever cada uma por volume, concentração de
   uso em pico de dia útil, concentração em fim de semana, proporção de assinantes e duração
   média das viagens?
   Define quantos "tipos" a equipe de planejamento vai usar como vocabulário comum.

2. **Qual perfil concentra o uso de commuter** (alto volume em dia útil, pico definido,
   maioria assinante)?
   É o grupo que mais justifica expansão de capacidade perto de transporte público.

3. **Existe um grupo de estações de baixíssimo uso**, e quantas estações caem nele?
   Candidatas a avaliação de desativação ou realocação.

4. **A tipologia se mantém estável** comparando duas metades temporais da base, ou estações
   trocam de perfil de um período pro outro?
   Tipologia instável não serve pra planejar investimento de longo prazo.

5. **Quantas componentes principais explicam a variação entre estações**, e quais atributos
   dominam?
   Mostra se algum atributo sozinho já separa a rede, ou se o perfil é genuinamente
   multidimensional.
