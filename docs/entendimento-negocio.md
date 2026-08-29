# Entendimento de negócio
## Marcos negociais
???+ abstract "Fase 1: Preparação do ambiente"
    - [x] Criar repositório
    - [x] Instalar ferramentas do projeto

???+ abstract "Fase 2: Entendimento de negócio"
    - [x] Elaborar projeto inicial
    - [x] Produzir relatório mineração dos dados

???+ abstract "Fase 3: Entendimento dos dados"    
    - [x] Gerar conjunto de dados
    - [x] Produzir relatório qualidade dos dados
    - [x] Realizar descrição dos dados
    - [x] Realizar análise exploratória
    - [x] Produzir relatório do entendimento dos dados

???+ abstract "Fase 4: Preparação dos dados"
    - [x] Gerar script de limpeza dos dados
    - [x] Gerar conjunto de dados processado
    - [x] Produzir relatório preparação dos dados

???+ abstract "Fase 5: Modelagem"
    - [x] Gerar desenho do experimento da modelagem
    - [x] Gerar script da modelagem
    - [x] Produzir relatório com os resultados

???+ abstract "Fase 6: Avaliação"
    - [x] Produzir relatório da avaliação dos resultados
    - [x] Produzir relatório das próximas etapas

???+ abstract "Fase 7: Implementação"
    - [x] Gerar desenho da implementação
    - [x] Desenvolver script da implementação
    - [x] Produzir relatório de monitoramento e manutenção dos modelos
    - [x] Produzir relatório final contendo todas as fases anteriores

## Avaliar a situação
A avaliação da situação de um projeto de ciência de dados é crucial para garantir o sucesso do projeto e maximizar o retorno sobre o investimento. Aqui estão algumas razões pelas quais é importante avaliar a situação de um projeto de ciência de dados:

- Recursos
- Requisitos do projeto
- Riscos
- Análise custo-benefício

Em resumo, a avaliação da situação de um projeto de ciência de dados é uma etapa crítica no processo de tomada de decisão e pode ajudar a maximizar o sucesso e o retorno sobre o investimento. Por isso, é importante dedicar tempo e esforços adequados para avaliar a situação do projeto antes de iniciá-lo.

### Recursos
Os recursos de um projeto de ciência de dados incluem uma combinação de recursos humanos, tecnológicos e financeiros. Recursos humanos incluem equipes de especialistas em ciência de dados, tecnologia da informação e negócios, que trabalham juntos para garantir o sucesso do projeto. Recursos tecnológicos incluem softwares de análise de dados, armazenamento de dados, infraestrutura de computação em nuvem e ferramentas de visualização de dados. Recursos financeiros incluem orçamentos para compra de tecnologia, contratação de equipes e gastos operacionais. É importante alocar adequadamente estes recursos para garantir o sucesso do projeto e maximizar o retorno sobre o investimento.

#### Equipe técnica
Um time técnico é responsável por garantir a eficiência e a qualidade de projetos de tecnologia da informação. Composto por profissionais como analistas de negócios, analistas de requisitos, arquitetos de dados, engenheiros de dados, analistas de business intelligence e cientistas de dados, o time trabalha em conjunto para compreender as necessidades dos negócios, coletar e armazenar dados relevantes, e transformá-los em insights valiosos para a tomada de decisões. Eles são essenciais para garantir a eficiência e a eficácia dos projetos de tecnologia da informação e ajudam a garantir que as soluções sejam alinhadas às estratégias de negócios. Abaixo segue o time com os repectivos nomes e funções:

|Nome|Cargo/ Função|E-mail|
|:---|:------------|:-----|
|Carlos Estellita|Cientista de dados — segmentação operacional|-|
|Eulidio Regadas|Cientista de dados — previsão de demanda|-|
|Alisson Nobre|Cientista de dados — tipologia de estações|-|

#### Especialistas de negócio
Projeto acadêmico — não há especialista de negócio externo dedicado. O professor da
disciplina cumpre esse papel de referência.

#### Equipe de infraestrutura
Não aplicável. O ambiente é local (uv, Python, Streamlit), mantido pelos próprios
integrantes — sem infraestrutura compartilhada dedicada.

#### Recursos financeiros
Custo zero: dados públicos (Citi Bike System Data) e apenas ferramentas open-source.

### Requisitos do projeto
A análise de requisitos é uma etapa iterativa e pode exigir várias revisões para garantir que todos os requisitos sejam cobertos e validados pelos stakeholders. Além disso, é importante manter uma comunicação clara e frequente com todas as partes interessadas para garantir que todos os requisitos sejam identificados e considerados no projeto.

#### Necessidades de negócio
Antecipar o desequilíbrio de bicicletas entre estações — hoje descoberto só quando uma
estação já está vazia ou saturada — para apoiar capacidade, previsão de demanda e rotas de
rebalanceamento.

#### Requisitos funcionais
Pipeline reprodutível de ingestão e preparação dos dados, três análises (tipologia,
previsão, segmentação) documentadas em notebook, e um painel (Streamlit) que reúna os
resultados para consulta.

#### Requisitos técnicos
No que tange ao campo ciência de dados dentro de projetos que envolvem essa área, almeja-se extrair insights significativos sobre os dados do projeto, para os interessados das áreas de negócio, utilizando-se uma abordagem multidisciplinar que combina princípios e práticas das áreas de matemática, estatística, inteligência artificial e engenharia da computação.

|Ferramenta            | Descrição                            |
|:---------------------|:--------------------------------     |
|:simple-github: Gitlab|Gerenciar o controle de versões.      |
|:simple-uv: uv|Para gerenciamento de libs do projeto.|
|:simple-python: uv python|Controle de versões do python.        |
|:simple-jupyter:Jupyter notebook|Ambiente para escrever os scripts necessários.|
|:fontawesome-solid-list-check: Python|Realizar as atividades de ETL, análise exploratória dos dados e construção de modelos preditivos, bem como atividades relacionadas.|
|:material-bookshelf: Bibliotecas|Pandas, numpy Scrapy, Selenium, requests, scikit-learn, Matplotlib, Seaborn, Plotly, Folium.|

#### Requisitos de dados
Histórico de viagens do Citi Bike Jersey City com estação, horário e tipo de usuário —
disponível publicamente, sem necessidade de dado privado (ver [Fonte dos dados](fonte-dados.md)).

### Riscos
Os projetos de ciência de dados apresentam alguns riscos que devem ser considerados e gerenciados para garantir o sucesso do projeto. Alguns dos riscos mais comuns incluem:

- Qualidade dos dados: A qualidade dos dados é uma preocupação crítica na ciência de dados, pois dados ruins podem levar a resultados errados ou imprecisos.
- Complexidade do projeto: Projetos de ciência de dados podem ser complexos e exigir recursos avançados, o que pode levar a problemas de escalabilidade e desafios técnicos.
- Segurança dos dados: É importante proteger os dados sensíveis e garantir a privacidade dos indivíduos, o que pode ser desafiador em projetos de ciência de dados.
- Falha de adesão ao projeto: O fracasso na adesão ao projeto pode resultar em baixa qualidade dos dados, atrasos no cronograma e custos excessivos.
- Inconsistência de dados: Diferentes fontes de dados podem fornecer informações inconsistentes, o que pode levar a resultados imprecisos ou equivocados.

É importante identificar e gerenciar estes riscos com antecedência para garantir o sucesso do projeto de ciência de dados.

### Análise custo-benefício
Custo baixo (dados públicos, ferramentas gratuitas, trabalho acadêmico); benefício
potencial é reduzir deslocamento desnecessário da equipe de rebalanceamento e a frequência
de estações vazias no horário de pico.

## Mineração de dados
Os três recortes de mineração de dados (tipologia, previsão de demanda, segmentação
operacional) estão detalhados por integrante em `notebooks/individual/<integrante>/`, com
os critérios técnicos declarados em [Critérios de sucesso](criterios-sucesso.md).

Após as transformações, os dados são armazenados no Data Warehouse corporativo para que outros profissionais envolvidos no projeto possam consumir os dados e atuar nas respectivas especialidades:

- Business intelligence
- Analytics
- Ciência de dados
- Governança dos dados

Todo processo da coleta de dados é influenciado por questões éticas, como a privacidade e a segurança dos dados. A área de governança de dados tem o foco em garantir que sejam cumpridas as leis e regulamentos aplicáveis, incluindo a proteção de dados pessoais, e que os dados coletados sejam usados ​​de maneira responsável e respeitosa.

Em resumo, essa é uma etapa crítica no processo de mineração de dados e requer planejamento cuidadoso e atenção aos detalhes para garantir resultados precisos e confiáveis. Os especialistas do negócio devem selecionar cuidadosamente as fontes de dados e garantir que as práticas de coleta de dados sejam éticas e adequadas às leis e regulamentos aplicáveis.