"""Caminhos e constantes visuais compartilhados pelo projeto.

Um único lugar para "onde cada coisa mora" — notebooks e módulos importam daqui
em vez de recalcular caminhos relativos ao diretório de trabalho atual.
"""

from __future__ import annotations

import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# Camadas de dados (ver docs/preparacao.md).
DADOS = RAIZ / "data"
DADOS_BRUTOS = DADOS / "raw"
DADOS_EXTERNOS = DADOS / "external"
DADOS_PROCESSADOS = DADOS / "processed"

# Dicionários de dados, manuais e material exploratório.
REFERENCES = RAIZ / "references"

# Saídas geradas por notebooks e tasks — não versionadas.
REPORTS = RAIZ / "reports"
FIGURES = REPORTS / "figures"
TABLES = REPORTS / "tables"

# Imagens publicadas pelo MkDocs (versionadas, ficam abaixo de docs/).
IMAGENS = RAIZ / "docs" / "imagens"
DOCS_EVIDENCIAS = IMAGENS / "evidencias"

DPI = 150

# Paleta da identidade visual (docs/assets/css/brand.css) — mantida em sincronia
# manualmente, já que o CSS não é importável a partir do Python.
AZUL_PROFUNDO = "#1B4965"
AZUL_MARINHO = "#123047"
AZUL_COBALTO = "#2A6F97"
AZUL_CLARO = "#62B6CB"
VERDE = "#74C69D"
AMARELO = "#F4D35E"
CORAL = "#EE6C4D"
ROSA = "#F2A6A6"
LARANJA = "#F49D6E"
ROXO = "#8E7DBE"

# Citi Bike Jersey City — ver src/data/citibike.py
CITIBIKE_JC_RAW_DIR = DADOS_BRUTOS / "citibike"

# Base unificada de viagens. Fica fora do repositório (arquivo grande, da ordem
# de centenas de MB); o caminho pode ser sobrescrito pela variável de ambiente
# CITIBIKE_JC_DATA_PATH para quem roda os notebooks a partir de uma base já
# baixada em outro lugar.
BASE_UNIFICADA = Path(
    os.environ.get("CITIBIKE_JC_DATA_PATH", DADOS_PROCESSADOS / "citibike_jc_unified.csv")
)
