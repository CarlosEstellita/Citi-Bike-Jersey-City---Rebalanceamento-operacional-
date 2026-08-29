"""06 — Aplicação Streamlit — entrega A6 (equipe).

Painel voltado ao negócio: reúne as três frentes de análise da equipe — tipologia de
estações, previsão de demanda e segmentação operacional — num só produto. É a fase de
implementação do CRISP-DM, não um painel de acompanhamento acadêmico, então não cita quem
fez qual entrega.

Executa com:
    uv run invoke app
    uv run streamlit run notebooks/06-aplicacao-streamlit.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# O arquivo roda via `streamlit run`, não a partir de `notebooks/` — usa
# `__file__` (confiável independente do diretório de onde o comando é
# chamado) em vez de `Path.cwd()`, que os notebooks usam.
RAIZ = Path(__file__).resolve().parent
while not (RAIZ / "pyproject.toml").exists() and RAIZ != RAIZ.parent:
    RAIZ = RAIZ.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src import config  # noqa: E402

st.set_page_config(
    page_title="Citi Bike Jersey City — Rebalanceamento", layout="wide", page_icon="🚲"
)

# A preparação, a modelagem e a avaliação (A3-A5) são entregas individuais — cada
# integrante grava as próprias tabelas em data/processed/<pasta>/ e
# reports/tables/{04-modelagem,05-avaliacao}/<pasta>/, para não colidir com as dos
# colegas. Esta aplicação é o produto da equipe (A6) e reúne as três pipelines sem
# expor de quem é cada pasta — nenhum nome aparece na interface.
PIPELINE_TIPOLOGIA = "alisson-nobre"
PIPELINE_PREVISAO = "eulidio-regadas"
PIPELINE_OPERACIONAL = "carlos-estellita"


def caminhos_pipeline(pasta: str) -> dict[str, Path]:
    return {
        "canvas": RAIZ / "notebooks" / "individual" / pasta / "01-canvas-perguntas.md",
        "canvas_pdf": RAIZ / "notebooks" / "individual" / pasta / "01-canvas-perguntas.pdf",
        "dados": config.DADOS_PROCESSADOS / pasta,
        "modelagem": config.TABLES / "04-modelagem" / pasta,
        "avaliacao": config.TABLES / "05-avaliacao" / pasta,
        "figuras": config.DOCS_EVIDENCIAS / "04-modelagem" / pasta,
    }


TIPOLOGIA = caminhos_pipeline(PIPELINE_TIPOLOGIA)
PREVISAO = caminhos_pipeline(PIPELINE_PREVISAO)
OPERACIONAL = caminhos_pipeline(PIPELINE_OPERACIONAL)


def carregar_tabela_projeto(caminho: Path) -> pd.DataFrame | None:
    """Lê uma tabela gravada por `io.salvar_tabela` (separador `;`, decimal `,`)."""
    if not caminho.exists():
        return None
    return pd.read_csv(caminho, sep=";", decimal=",")


def carregar_canvas(caminho: Path) -> str | None:
    """Lê um canvas em Markdown e corta o cabeçalho de entrega individual —
    mostra só o conteúdo a partir do primeiro separador `---`."""
    if not caminho.exists():
        return None
    conteudo = caminho.read_text(encoding="utf-8")
    partes = conteudo.split("---", 1)
    return partes[1] if len(partes) > 1 else conteudo


def exibir_criterios(caminho: Path) -> None:
    criterios = carregar_tabela_projeto(caminho)
    if criterios is None:
        return
    st.subheader("Critérios técnicos de aceite")
    exibicao = criterios.copy()
    exibicao["atende"] = exibicao["atende"].map({"sim": "✅", "não": "❌"})
    st.dataframe(exibicao, hide_index=True, width="stretch")


# ----------------------------------------------------------------------------
# Navegação
# ----------------------------------------------------------------------------
st.sidebar.title("🚲 Citi Bike Jersey City")
st.sidebar.caption("Rebalanceamento operacional — projeto CRISP-DM")

pagina = st.sidebar.radio(
    "Navegação",
    [
        "O problema",
        "Análise exploratória",
        "Tipologia de estações",
        "Previsão de demanda",
        "Janelas de operação",
        "Protocolos operacionais",
        "Sobre",
    ],
)

# ----------------------------------------------------------------------------
# O problema
# ----------------------------------------------------------------------------
if pagina == "O problema":
    st.title("O problema")

    st.markdown(
        """
**Contextualização.** O Citi Bike Jersey City é um sistema de bicicletas compartilhadas
com estações fixas, em operação contínua desde setembro de 2015. A rede opera de forma
desequilibrada: algumas estações acumulam bicicletas ao longo do dia, outras esvaziam —
hoje esse rebalanceamento é reativo, feito caso a caso pela equipe de campo.

A equipe atacou esse problema por três frentes complementares, cada uma respondendo a uma
pergunta diferente sobre a mesma rede.
"""
    )

    frentes = [
        (
            "Tipologia de estações",
            TIPOLOGIA,
            "Que tipo de estação é cada uma, olhando o padrão de uso?",
        ),
        (
            "Previsão de demanda",
            PREVISAO,
            "Quantas partidas esperar numa estação, numa hora específica?",
        ),
        (
            "Segmentação operacional",
            OPERACIONAL,
            "Como agrupar janelas de tempo em protocolos de rebalanceamento?",
        ),
    ]

    for titulo, caminhos, pergunta in frentes:
        with st.expander(f"**{titulo}** — {pergunta}"):
            conteudo_canvas = carregar_canvas(caminhos["canvas"])
            if conteudo_canvas:
                st.markdown(conteudo_canvas, unsafe_allow_html=True)
            elif caminhos["canvas_pdf"].exists():
                # O PDF existe, mas embuti-lo aqui traria de volta o cabeçalho
                # "Entrega individual — <nome>" que esta aplicação existe para
                # não mostrar — por isso não é exibido diretamente.
                st.info(
                    "O canvas desta frente está publicado em PDF no repositório, mas "
                    "esta aplicação só exibe a versão em Markdown (sem o cabeçalho de "
                    "entrega individual). Peça para manter também um "
                    "`01-canvas-perguntas.md`."
                )
            else:
                st.info("Canvas ainda não publicado para esta frente.")

# ----------------------------------------------------------------------------
# Análise exploratória (compartilhada pela equipe)
# ----------------------------------------------------------------------------
elif pagina == "Análise exploratória":
    st.title("Análise exploratória de dados")
    st.caption(
        "Única para toda a equipe — gerada por `notebooks/02-analise-exploratoria-equipe.ipynb`."
    )

    caminho_manifesto = config.REFERENCES / "manifesto-dicionario.json"
    if caminho_manifesto.exists():
        manifesto = json.loads(caminho_manifesto.read_text(encoding="utf-8"))
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Viagens na base", f"{manifesto['linhas']:,}".replace(",", "."))
        col2.metric("Colunas", manifesto["colunas"])
        col3.metric("Período", f"{manifesto['periodo'][0]} a {manifesto['periodo'][1]}")
        col4.metric("Arquivos de origem", manifesto["arquivos_de_origem"])

    FIGURAS_EDA = [
        ("volume-mensal", "Volume de viagens por mês"),
        ("hora-x-tipo-dia", "Distribuição das viagens por hora × tipo de dia"),
        ("saldo-liquido-por-estacao", "Saldo líquido por estação (prévia da janela de operação)"),
        ("member-casual-ao-longo-do-tempo", "Composição de member_casual — a virada de esquema"),
        ("duracao-viagem-plausivel", "Duração da viagem (recorte plausível)"),
        ("duracao-por-tipo-usuario", "Duração da viagem por tipo de usuário"),
        ("tipo-bicicleta-e-usuario", "Tipo de bicicleta e tipo de usuário"),
        ("top-corredores-od", "Corredores origem→destino mais frequentes"),
        ("correlacao-numericas", "Correlação entre variáveis numéricas"),
        ("preenchimento-por-coluna", "Preenchimento por coluna"),
    ]
    pasta_evidencias = config.DOCS_EVIDENCIAS / "analise-exploratoria"

    if pasta_evidencias.exists():
        colunas = st.columns(2)
        for i, (nome_arquivo, legenda) in enumerate(FIGURAS_EDA):
            caminho_imagem = pasta_evidencias / f"{nome_arquivo}.png"
            if caminho_imagem.exists():
                colunas[i % 2].image(str(caminho_imagem), caption=legenda, width="stretch")
    else:
        st.info(
            "Nenhuma figura encontrada em docs/imagens/evidencias/analise-exploratoria/ — "
            "execute notebooks/02-analise-exploratoria-equipe.ipynb primeiro."
        )

# ----------------------------------------------------------------------------
# Tipologia de estações (A3-A5 — frente 1)
# ----------------------------------------------------------------------------
elif pagina == "Tipologia de estações":
    st.title("Tipologia de estações")
    st.caption(
        "Agrupamento por estação (volume, concentração de pico, fim de semana, "
        "assinantes e duração) — apoia decisão de capacidade, não de rebalanceamento diário."
    )

    perfil = carregar_tabela_projeto(TIPOLOGIA["modelagem"] / "perfil-dos-clusters.csv")
    if perfil is None:
        st.info("Os resultados desta frente ainda não foram publicados.")
    else:
        exibir_criterios(TIPOLOGIA["avaliacao"] / "criterios-tecnicos.csv")

        st.subheader("Perfil de cada grupo")
        st.dataframe(perfil, hide_index=True, width="stretch")

        caminho_pca = TIPOLOGIA["figuras"] / "tipologia-em-pca.png"
        caminho_mapa = TIPOLOGIA["figuras"] / "tipologia-no-mapa.png"
        if caminho_pca.exists() or caminho_mapa.exists():
            col1, col2 = st.columns(2)
            if caminho_pca.exists():
                col1.image(
                    str(caminho_pca),
                    caption="Tipologia nas duas primeiras componentes principais",
                    width="stretch",
                )
            if caminho_mapa.exists():
                col2.image(str(caminho_mapa), caption="Tipologia no mapa", width="stretch")

        estabilidade = carregar_tabela_projeto(
            TIPOLOGIA["modelagem"] / "estabilidade-entre-metades.csv"
        )
        if estabilidade is not None:
            st.subheader("Estabilidade entre duas metades temporais")
            st.dataframe(estabilidade, hide_index=True, width="stretch")

# ----------------------------------------------------------------------------
# Previsão de demanda (A3-A5 — frente 2)
# ----------------------------------------------------------------------------
elif pagina == "Previsão de demanda":
    st.title("Previsão de demanda")
    st.caption(
        "Regressão para estimar partidas por estação, mês, tipo de dia e hora, comparada "
        "contra o baseline mais simples possível: a média histórica da mesma janela."
    )

    resultado = carregar_tabela_projeto(PREVISAO["modelagem"] / "modelo-vs-baseline.csv")
    if resultado is None:
        st.info("Os resultados desta frente ainda não foram publicados.")
    else:
        exibir_criterios(PREVISAO["avaliacao"] / "criterios-tecnicos.csv")

        st.subheader("Modelo vs. baseline")
        st.dataframe(
            resultado[["abordagem", "mae", "rmse", "r2"]], hide_index=True, width="stretch"
        )

        caminho_comparacao = PREVISAO["figuras"] / "modelo-vs-baseline.png"
        caminho_importancia = PREVISAO["figuras"] / "importancia-features.png"
        if caminho_comparacao.exists() or caminho_importancia.exists():
            col1, col2 = st.columns(2)
            if caminho_comparacao.exists():
                col1.image(
                    str(caminho_comparacao), caption="Erro do modelo vs. baseline", width="stretch"
                )
            if caminho_importancia.exists():
                col2.image(
                    str(caminho_importancia), caption="Importância de cada feature", width="stretch"
                )

        erro_por_estacao = carregar_tabela_projeto(PREVISAO["modelagem"] / "erro-por-estacao.csv")
        if erro_por_estacao is not None:
            st.subheader("Estações com maior erro de previsão")
            st.dataframe(
                erro_por_estacao.sort_values("erro_medio", ascending=False).head(10),
                hide_index=True,
                width="stretch",
            )

# ----------------------------------------------------------------------------
# Janelas de operação (A3 — frente 3)
# ----------------------------------------------------------------------------
elif pagina == "Janelas de operação":
    st.title("Janelas de operação")
    st.caption(
        "Entidade de análise: (estação, tipo de dia, hora) — "
        "saída da preparação dos dados desta frente."
    )

    caminho_janelas = OPERACIONAL["dados"] / "janelas_referencia.csv"
    if caminho_janelas.exists():
        janelas = pd.read_csv(caminho_janelas)

        tipos_dia = sorted(janelas["tipo_dia"].unique())
        filtro_tipo_dia = st.multiselect("Tipo de dia", tipos_dia, default=tipos_dia)
        janelas_filtradas = janelas[janelas["tipo_dia"].isin(filtro_tipo_dia)]

        col1, col2, col3 = st.columns(3)
        col1.metric("Janelas com volume", f"{len(janelas_filtradas):,}".replace(",", "."))
        col2.metric(
            "Partidas no recorte",
            f"{int(janelas_filtradas['partidas'].sum()):,}".replace(",", "."),
        )
        col3.metric("Estações distintas", janelas_filtradas["start_station_id"].nunique())

        st.subheader("Saldo líquido por estação")
        saldo_estacao = (
            janelas_filtradas.groupby(["start_station_id", "nome_estacao", "lat", "lng"])[
                "saldo_liquido"
            ]
            .sum()
            .reset_index()
        )

        fig, ax = plt.subplots(figsize=(7, 8))
        dispersao = ax.scatter(
            saldo_estacao["lng"],
            saldo_estacao["lat"],
            c=saldo_estacao["saldo_liquido"],
            cmap="RdBu_r",
            vmin=-saldo_estacao["saldo_liquido"].abs().quantile(0.98),
            vmax=saldo_estacao["saldo_liquido"].abs().quantile(0.98),
            s=30,
            edgecolor="white",
            linewidth=0.3,
        )
        ax.set_xlabel("Longitude")
        ax.set_ylabel("Latitude")
        ax.set_aspect("equal")
        plt.colorbar(dispersao, ax=ax, label="Saldo (partidas − chegadas)")
        st.pyplot(fig)

        st.subheader("Estações com maior saldo (positivo ou negativo)")
        top_desequilibrio = saldo_estacao.reindex(
            saldo_estacao["saldo_liquido"].abs().sort_values(ascending=False).index
        ).head(15)
        st.dataframe(
            top_desequilibrio[["nome_estacao", "saldo_liquido"]].rename(
                columns={"nome_estacao": "Estação", "saldo_liquido": "Saldo líquido"}
            ),
            hide_index=True,
            width="stretch",
        )

        with st.expander("Tabela completa de janelas"):
            st.dataframe(janelas_filtradas, hide_index=True, width="stretch")
    else:
        st.info("Os resultados da preparação dos dados desta frente ainda não foram publicados.")

# ----------------------------------------------------------------------------
# Protocolos operacionais (A4/A5 — frente 3)
# ----------------------------------------------------------------------------
elif pagina == "Protocolos operacionais":
    st.title("Clusters e protocolos operacionais")
    st.caption("Saída da modelagem e da avaliação técnica desta frente.")

    perfil = carregar_tabela_projeto(OPERACIONAL["modelagem"] / "perfil-dos-clusters.csv")

    if perfil is None:
        st.info("Os resultados da modelagem (A4) ainda não foram publicados.")
    else:
        exibir_criterios(OPERACIONAL["avaliacao"] / "criterios-tecnicos.csv")

        st.subheader("Perfil de cada grupo")
        st.dataframe(perfil, hide_index=True, width="stretch")

        caminho_pca_scatter = OPERACIONAL["figuras"] / "clusters-em-pca.png"
        caminho_pca_variancia = OPERACIONAL["figuras"] / "pca-variancia-acumulada.png"
        if caminho_pca_scatter.exists() or caminho_pca_variancia.exists():
            col_scatter, col_variancia = st.columns(2)
            if caminho_pca_scatter.exists():
                col_scatter.image(
                    str(caminho_pca_scatter),
                    caption="Janelas nas duas primeiras componentes principais",
                    width="stretch",
                )
            if caminho_pca_variancia.exists():
                col_variancia.image(
                    str(caminho_pca_variancia),
                    caption="PCA — variância acumulada",
                    width="stretch",
                )

        estabilidade = carregar_tabela_projeto(
            OPERACIONAL["modelagem"] / "estabilidade-entre-metades.csv"
        )
        if estabilidade is not None:
            st.subheader("Estabilidade entre duas metades temporais independentes")
            st.dataframe(estabilidade, hide_index=True, width="stretch")

        caminho_geografico = OPERACIONAL["figuras"] / "dbscan-geografico-diagnostico.png"
        if caminho_geografico.exists():
            with st.expander(
                "Diagnóstico — o clustering está descrevendo geografia ou comportamento?"
            ):
                st.image(
                    str(caminho_geografico),
                    caption="DBSCAN só sobre latitude/longitude, para comparação",
                )
                st.caption(
                    "Se este resultado (só posição) coincidisse com o clustering principal "
                    "(fluxo, duração e perfil de usuário), a segmentação estaria apenas "
                    "redescobrindo a localização das estações — não um regime operacional."
                )

        interpretacao = carregar_tabela_projeto(
            OPERACIONAL["avaliacao"] / "interpretacao-protocolos.csv"
        )
        if interpretacao is not None:
            st.subheader("Interpretação — protocolos operacionais propostos")
            st.dataframe(interpretacao, hide_index=True, width="stretch")

        corredores = carregar_tabela_projeto(
            OPERACIONAL["modelagem"] / "corredores-od-suporte-lift.csv"
        )
        if corredores is not None and len(corredores):
            st.subheader("Corredores origem→destino mais fortes (pico da manhã)")
            st.dataframe(
                corredores[["origem_nome", "destino_nome", "viagens", "suporte", "lift"]],
                hide_index=True,
                width="stretch",
            )

# ----------------------------------------------------------------------------
# Sobre
# ----------------------------------------------------------------------------
elif pagina == "Sobre":
    st.title("Sobre esta aplicação")
    st.markdown(
        """
Esta aplicação é a entrega **A6** (equipe) do projeto — reúne as três frentes de análise
num só produto, sem recalcular nada pesado em tempo real: lê os CSVs e imagens que os
notebooks já gravaram em `data/processed/`, `reports/tables/` e `docs/imagens/evidencias/`.

**Como reproduzir o que esta aplicação mostra:**

```bash
uv run invoke ingestao      # data/raw — baixa os arquivos do Citi Bike Jersey City
uv run invoke preparacao    # data/processed/citibike_jc_unified.csv — unifica os esquemas
uv run invoke app           # abre esta aplicação
```

Cada página é alimentada por uma etapa do projeto:

| Página | Contextualização |
|:---|:---|
| O problema | Entendimento do negócio — as três frentes |
| Análise exploratória | Análise exploratória de dados, compartilhada pela equipe |
| Tipologia de estações | Preparação, modelagem e avaliação — frente 1 |
| Previsão de demanda | Preparação, modelagem e avaliação — frente 2 |
| Janelas de operação | Preparação dos dados — frente 3 |
| Protocolos operacionais | Modelagem e avaliação técnica — frente 3 |
        """
    )
