# Citi Bike Jersey City — Rebalanceamento operacional

O Citi Bike Jersey City é um sistema de bicicletas compartilhadas com estações fixas, em
operação contínua desde setembro de 2015. O uso não é uniforme: algumas estações acumulam
bicicletas ao longo do dia, outras esvaziam, e hoje o rebalanceamento é reativo — a equipe
de campo age depois que uma estação já ficou vazia ou saturada, não antes.

Este projeto usa o histórico de viagens do sistema (6,8 milhões de registros, 2015-09 a
2026-07) para atacar esse problema por três frentes complementares, cada uma conduzida como
um ciclo CRISP-DM independente. O relatório completo está em
[`reports/relatorio-final/relatorio-final.pdf`](reports/relatorio-final/relatorio-final.pdf).

## Objetivos e resultados-chave

- **Tipologia de estações** — agrupar estações por padrão real de uso, para apoiar decisão
  de capacidade (onde ampliar, onde avaliar desativação).
  - Perfil por estação (volume, concentração de pico, fim de semana, assinantes, duração)
  - Clustering K-means, número de grupos escolhido pela silhueta
  - Resultado: 2 grupos estáveis (alto uso / baixo uso) — menos que os 3 a 6 previstos
- **Previsão de demanda** — estimar partidas por estação e horário, para reabastecimento
  proativo.
  - Regressão (random forest) validada em meses fora da amostra de treino
  - Comparada sempre contra o baseline da média histórica
  - Resultado: o baseline não foi superado — achado reportado como está
- **Segmentação operacional** — agrupar janelas de tempo (estação, tipo de dia, hora) em
  protocolos de rebalanceamento.
  - Clustering DBSCAN sobre fluxo, duração e perfil de usuário
  - Diagnóstico geográfico para confirmar que a segmentação não é só posição
  - Resultado: 3 grupos + ruído, com o sinal mais valioso concentrado num grupo pequeno

Os critérios técnicos de cada frente estão em
[`docs/criterios-sucesso.md`](docs/criterios-sucesso.md), e a leitura honesta de cada um —
inclusive os não atendidos — em [`docs/avaliacao.md`](docs/avaliacao.md).

## Conteúdo

| Notebook / arquivo | O que faz |
|:---|:---|
| `notebooks/00-dicionario-dados.ipynb` | Apura e publica o dicionário de dados da base unificada |
| `notebooks/02-analise-exploratoria-equipe.ipynb` | Análise exploratória compartilhada pela equipe |
| `notebooks/individual/<integrante>/01-canvas-perguntas.md` | Canvas do problema e perguntas orientadas a dados de cada frente |
| `notebooks/individual/<integrante>/02-relatorio-de-analise-e-insights` | Relatório individual de insights de cada integrante |
| `notebooks/individual/<integrante>/03-preparacao-dados.ipynb` | Preparação dos dados de cada frente (grão, limpeza, período de referência) |
| `notebooks/individual/<integrante>/04-modelagem.ipynb` | Modelagem de cada frente (clustering ou regressão) |
| `notebooks/individual/<integrante>/05-avaliacao.ipynb` | Avaliação técnica de cada frente contra os critérios do canvas |
| `notebooks/06-aplicacao-streamlit.py` | Aplicação que reúne as três frentes num único painel |
| `reports/relatorio-final/relatorio-final.tex` | Fonte LaTeX do relatório final da equipe |

## Utilização

Este projeto usa o [uv](https://docs.astral.sh/uv/) como gerenciador de dependências e
ambientes virtuais.

```bash
# Instalar o uv (caso ainda não tenha)
# https://docs.astral.sh/uv/getting-started/installation/

# Criar o ambiente virtual e instalar todas as dependências (usa o uv.lock)
uv sync

# Instalar os hooks de pre-commit (ruff + nbstripout)
uv run pre-commit install

# Baixar os dados brutos e gerar a base unificada
uv run invoke ingestao
uv run invoke preparacao

# Listar as tarefas disponíveis do projeto
uv run invoke --list

# Exemplos de tarefas
uv run invoke lab     # Abre o JupyterLab
uv run invoke app     # Executa a aplicação Streamlit
uv run invoke docs    # Serve a documentação localmente
uv run invoke lint    # Verifica o código com o ruff
uv run invoke test    # Executa os testes com o pytest

# Adicionar uma nova dependência
uv add <pacote>
```

Duas formas equivalentes de abrir a documentação e a aplicação, caso prefira rodar direto
em vez de usar as tarefas do `invoke`:

```bash
# Documentação (site do MkDocs), em http://127.0.0.1:8000
uv run invoke docs

# Aplicação Streamlit
uv run streamlit run notebooks/06-aplicacao-streamlit.py
```

A versão do Python utilizada está fixada em [`.python-version`](.python-version); o `uv`
instala e usa essa versão automaticamente.

Para recompilar o relatório final (`reports/relatorio-final/relatorio-final.pdf`) a partir
do `.tex`, é necessária uma distribuição LaTeX (ex.: MiKTeX) — ver a extensão **LaTeX
Workshop** do VS Code, já configurada em [`.vscode/settings.json`](.vscode/settings.json).

## Desenvolvedores

- Alisson Nobre — tipologia de estações
- Carlos Estellita — segmentação operacional
- Eulidio Regadas — previsão de demanda

## Organização de diretórios

```
.
├── data/                   # Dados do projeto (fora do git; reproduzido com `invoke ingestao`/`preparacao`)
│   ├── processed/           # Base unificada e tabelas preparadas por integrante
│   └── raw/                 # Arquivos mensais baixados da fonte, sem alteração
├── docs/                   # Documentação do projeto publicada com o MkDocs
├── notebooks/
│   ├── 00-dicionario-dados.ipynb
│   ├── 02-analise-exploratoria-equipe.ipynb
│   ├── 06-aplicacao-streamlit.py
│   └── individual/<integrante>/   # Canvas, preparação, modelagem e avaliação de cada frente
├── references/             # Dicionário de dados publicado
├── reports/                # Figuras, tabelas e o relatório final (versionados)
│   ├── figures/
│   ├── tables/
│   └── relatorio-final/
├── src/
│   ├── config.py            # Caminhos e paleta compartilhados pelo projeto
│   ├── data/                # Ingestão, unificação e dicionário da base do Citi Bike
│   └── utils/                # Utilidades de notebook (estilo, salvar figura/tabela)
├── tests/                  # Testes automatizados executados com o pytest
├── .pre-commit-config.yaml # Hooks de qualidade executados antes de cada commit (ruff, nbstripout)
├── .python-version         # Versão do Python utilizada pelo uv para criar o ambiente
├── mkdocs.yml              # Configuração do site de documentação
├── pyproject.toml          # Arquivo de dependências para reprodução do projeto
├── uv.lock                 # Lockfile do uv
├── README.md               # Este arquivo
└── tasks.py                # Tarefas do invoke (ingestao, preparacao, app, docs, lint, test)
```


## Aviso

O Github eventualmente apresenta o erro "Error rendering embedded code Invalid PDF" por conta de falha no visualizador de PDF integrado. Dessa forma, talvez seja necessário abrir os arquivos localmente. Estes são `notebooks/individual/carlos-estellita/01-canvas-perguntas.pdf`, `notebooks/individual/carlos-estellita/02-relatorio-de-analise-e-insights.pdf` e `reports/relatorio-final/relatorio-final.pdf`.
