# 01 — Canvas do problema e perguntas orientadas a dados

**Entrega individual — CRISP-DM fase 1 — entendimento do negócio** · Mobilidade urbana ·
Citi Bike System Data, recorte Jersey City

Integrante: **Carlos Estellita**

> Versão editável do `01-canvas-perguntas.pdf` nesta mesma pasta — mesmo conteúdo, em
> Markdown para ficar diffável no git e para a aplicação Streamlit conseguir renderizar
> sem o cabeçalho de entrega individual.

---

## Canvas do problema

### 1. Contexto de negócio

Operador de um sistema de bicicletas compartilhadas com estações fixas, em funcionamento
contínuo em Jersey City desde setembro de 2015. Três áreas decidem sobre o mesmo ativo sem
uma linguagem comum: Operações faz o rebalanceamento diário, Planejamento define onde
instalar ou desativar docas, Marketing cuida da conversão de usuário casual em assinante.

### 2. A dor

O sistema é tratado como uniforme no espaço e no tempo. O rebalanceamento é reativo: a
equipe age depois da reclamação de estação vazia, não antes. São 533 estações de origem, e
sem uma tipologia cada uma depende da intuição de quem está no plantão, o que não escala
nem sobrevive à troca de equipe. O usuário perde a bicicleta no pico; a operação gasta
caminhão em estações que se reequilibrariam sozinhas.

### 3. Objetivo de negócio

Trocar o protocolo único por no máximo cinco protocolos operacionais, cada um ligado a um
tipo de estação em determinada janela do dia, de modo que a equipe de campo saiba o que
fazer sem consultar caso a caso. O teto de cinco vem da restrição orçamentária da diretoria:
quinze grupos equivalem, na prática, a nenhum.

### 4. Critério de sucesso do negócio

Reduzir em 20%, seis meses após a implantação, o número de janelas em que uma estação
atinge saldo acumulado extremo, comparado à mesma janela do ano anterior.

É uma medida indireta, e vale registrar isso desde já: a base guarda viagens, não ocupação
de doca nem capacidade instalada. Esvaziamento e saturação são inferidos pelo saldo entre
partidas e chegadas, não observados.

### 5. Meta de mineração

Agrupar as janelas de operação em até cinco grupos, a partir de atributos de fluxo,
duração e perfil de usuário. Em apoio: DBSCAN para isolar as janelas que não pertencem a
regime nenhum (aqui o ruído é produto, não resíduo), PCA para visualização e para checar
redundância entre atributos, e regras de associação sobre pares origem→destino, para testar
se os corredores de deslocamento sustentam ou contradizem a segmentação.

### 6. Critério de sucesso técnico

Entre três e cinco grupos; silhueta média a partir de 0,25; nenhum grupo com menos de 5%
das janelas, porque grupo minúsculo não sustenta protocolo próprio; ruído do DBSCAN entre
2% e 15%. A solução escolhida precisa se repetir em duas metades temporais independentes
da base.

### 7. Entidade de análise

Cada linha é uma janela de operação: a tripla (`start_station_id`, tipo de dia, hora), com
tipo de dia entre útil e fim de semana. Teto de 533 × 2 × 24 = 25.584 janelas, menos depois
de descartar as sem volume.

Cada janela é descrita por partidas, chegadas, saldo líquido, duração mediana, proporção de
assinantes e coordenadas da estação. A viagem individual foi descartada porque 6,8 milhões
de linhas inviabilizam hierárquica e Mean Shift, e uma viagem isolada diz pouco. A estação
sozinha também, porque perderia o eixo temporal — justamente o que impede o DBSCAN de
apenas redescobrir a geografia das docas.

### 8. Fonte e volume

`citibike_jc_unified.csv`, união de 131 arquivos mensais publicados pela NYC Bike Share /
Lyft: 6.799.804 linhas por 19 colunas, de setembro de 2015 a julho de 2026. São 533
estações de origem distintas para apenas 482 nomes, e 1.229 estações de destino.

Licença NYCBS Data Use Policy: uso não comercial com atribuição. Não é Creative Commons,
então o CSV consolidado não deve ir para repositório público sem leitura dos termos, só a
base agregada por janela, que é derivada.

### 9. Perguntas orientadas a dados

Cinco perguntas na seção seguinte.

### 10. Restrições e riscos

O risco central é conceitual: um DBSCAN sobre latitude e longitude puras apenas redescobre
as estações fixas, resultado trivial. O espaço de atributos precisa carregar tempo, duração
e perfil de usuário.

A base tem dois esquemas, com a virada em fevereiro de 2021. `ride_id` e `rideable_type`
cobrem 75% das linhas; `bike_id`, `birth_year` e `gender` cobrem só o período antigo.
Nenhuma das cinco entra na modelagem de um recorte que atravesse a virada, ou a ausência
seria lida como comportamento. `member_casual` tem quatro valores, com `member`/`casual`
do esquema novo convivendo com `Subscriber`/`Customer` do antigo: sem harmonizar, o
algoritmo separa época de coleta.

Há valores impossíveis a filtrar: `trip_duration_sec` vai de −3.463 segundos a 234 dias,
`end_lat` e `end_lng` contêm zero, e `birth_year` começa em 1887. Os 533 identificadores
para 482 nomes indicam renomeação de estações ao longo dos anos, e agregar sem consolidar
duplica estação física.

Onze anos cobrem a expansão do sistema, a pandemia e a chegada das bicicletas elétricas. É
preciso recortar um período de referência para modelar e usar o histórico completo apenas
para testar estabilidade. Por fim, `birth_year` e `gender` ficam de fora: além da cobertura
parcial, segmentar operação por gênero declarado não tem justificativa e cria risco
reputacional.

### 11. Ação esperada por grupo

Cada grupo recebe um protocolo com dono e periodicidade. Rebalanceamento define
prioridade, sentido e janela de atuação do caminhão. Capacidade aponta estações candidatas
a ampliação ou realocação de docas. Comercial indica onde e quando abordar o usuário
casual. Monitoramento manda para inspeção manual as janelas classificadas como ruído.

---

## Perguntas orientadas a dados

Cada pergunta é específica, mensurável, alcançável com os dados que temos, relevante para
uma decisão e delimitada no tempo.

1. **Quantos regimes de uso emergem** quando cada janela é descrita por partidas, chegadas,
   saldo líquido, duração mediana e proporção de assinantes, e qual deles concentra mais de
   30% das partidas do período de referência?
   *Define quantos protocolos serão escritos e qual recebe a maior parte do orçamento
   operacional.*

2. **Que percentual das janelas é classificado como ruído** por um DBSCAN com
   `metric='haversine'`, `eps` equivalente a 300 m e `min_samples = 2d`, e em que horários e
   estações esse ruído se concentra?
   *Alimenta a fila de inspeção manual e revela estações que nenhum protocolo padrão
   cobre.*

3. **Quais pares origem→destino ocorrem juntos** com suporte a partir de 1% e lift a partir
   de 1,5 nas viagens de dia útil entre 7h e 10h, e esses corredores atravessam as
   fronteiras dos grupos encontrados?
   *Se um corredor forte liga dois grupos, o rebalanceamento precisa ser planejado em par
   de estações, não estação a estação.*

4. **Qual a diferença, em pontos percentuais, na proporção de assinantes** entre o grupo de
   maior e o de menor saldo líquido médio, e ela se mantém quando o período de referência é
   deslocado em doze meses?
   *Direciona a campanha de conversão e testa se a segmentação é estável o bastante para
   sustentar investimento comercial.*

5. **Quantas componentes principais retêm ao menos 80% da variância** dos atributos
   padronizados, e quais atributos originais dominam as duas primeiras?
   *Indica se a coleta futura pode ser simplificada e gera o gráfico de duas dimensões
   usado no pitch.*
