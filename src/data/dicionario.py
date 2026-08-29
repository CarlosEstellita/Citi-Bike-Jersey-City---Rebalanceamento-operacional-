"""Metadados de negócio da base unificada do Citi Bike Jersey City.

Fonte única de tipo, descrição e disponibilidade de cada coluna — declarada
aqui em vez de redigitada em cada notebook que precisar dela. `src/data/citibike.py`
consulta este módulo para decidir, coluna a coluna, se a apuração mede
intervalo (min/máx) ou cardinalidade, e `notebooks/00-dicionario-dados.ipynb`
junta esses metadados com a apuração numérica da base real.
"""

from __future__ import annotations

# As 19 colunas da base unificada, na ordem de exportação: proveniência da
# extração, identificação da viagem, tempo, estação de origem, estação de
# destino e perfil do usuário.
COLUNAS = [
    "source_file",
    "source_month",
    "ride_id",
    "rideable_type",
    "bike_id",
    "started_at",
    "ended_at",
    "trip_duration_sec",
    "start_station_id",
    "start_station_name",
    "start_lat",
    "start_lng",
    "end_station_id",
    "end_station_name",
    "end_lat",
    "end_lng",
    "member_casual",
    "birth_year",
    "gender",
]

TIPOS = {
    "source_file": "texto",
    "source_month": "texto (AAAA-MM)",
    "ride_id": "texto (identificador)",
    "rideable_type": "categórico",
    "bike_id": "texto (identificador, legado)",
    "started_at": "data-hora",
    "ended_at": "data-hora",
    "trip_duration_sec": "inteiro",
    "start_station_id": "texto (identificador)",
    "start_station_name": "texto",
    "start_lat": "float",
    "start_lng": "float",
    "end_station_id": "texto (identificador)",
    "end_station_name": "texto",
    "end_lat": "float",
    "end_lng": "float",
    "member_casual": "categórico",
    "birth_year": "inteiro (legado)",
    "gender": "categórico (legado, 0/1/2)",
}

DESCRICOES = {
    "source_file": (
        "Nome do arquivo mensal de origem (ex.: JC-202209-citibike-tripdata.csv) — rastreia "
        "cada linha até a extração que a gerou."
    ),
    "source_month": "Mês da extração de origem, no formato AAAA-MM, derivado do nome do arquivo.",
    "ride_id": "Identificador único da viagem no esquema novo. Não existe no esquema antigo.",
    "rideable_type": (
        "Tipo de bicicleta (classic_bike, electric_bike, docked_bike). Só existe no esquema novo."
    ),
    "bike_id": (
        "Identificador da bicicleta física usada na viagem. Só existe no esquema antigo — o "
        "esquema novo não numera bicicletas individualmente."
    ),
    "started_at": (
        "Data e hora de início da viagem, em horário local (Trip Duration/Start Time no "
        "esquema antigo, started_at no novo)."
    ),
    "ended_at": (
        "Data e hora de término da viagem, em horário local (Stop Time no esquema antigo, "
        "ended_at no novo)."
    ),
    "trip_duration_sec": (
        "Duração da viagem em segundos. Copiada diretamente no esquema antigo (Trip Duration); "
        "calculada como ended_at − started_at para linhas do esquema novo, que não publica "
        "esse campo."
    ),
    "start_station_id": "Identificador da estação de origem.",
    "start_station_name": "Nome da estação de origem.",
    "start_lat": "Latitude da estação de origem.",
    "start_lng": "Longitude da estação de origem.",
    "end_station_id": "Identificador da estação de destino.",
    "end_station_name": "Nome da estação de destino.",
    "end_lat": "Latitude da estação de destino.",
    "end_lng": "Longitude da estação de destino.",
    "member_casual": (
        "Tipo de usuário. Esquema novo publica member/casual; esquema antigo publica "
        "Subscriber/Customer no mesmo campo — os dois vocabulários convivem sem tradução (ver "
        "achado sobre rótulo divergente em docs/entendimento-dados.md)."
    ),
    "birth_year": (
        "Ano de nascimento declarado pelo usuário. Só existe no esquema antigo — o esquema "
        "novo não coleta esse dado."
    ),
    "gender": (
        "Gênero autodeclarado, codificado como 0 (não informado), 1 (masculino) ou 2 "
        "(feminino). Só existe no esquema antigo."
    ),
}

# Descrição textual do período de disponibilidade — categoria_periodo() extrai
# o rótulo de três estados a partir daqui.
DISPONIBILIDADE = {
    "source_file": "todas as extrações",
    "source_month": "todas as extrações",
    "ride_id": "esquema novo — a partir de 2021-02",
    "rideable_type": "esquema novo — a partir de 2021-02",
    "bike_id": "esquema antigo — até 2021-01",
    "started_at": "todas as extrações",
    "ended_at": "todas as extrações",
    "trip_duration_sec": "todas as extrações",
    "start_station_id": "todas as extrações",
    "start_station_name": "todas as extrações",
    "start_lat": "todas as extrações",
    "start_lng": "todas as extrações",
    "end_station_id": "todas as extrações",
    "end_station_name": "todas as extrações",
    "end_lat": "todas as extrações",
    "end_lng": "todas as extrações",
    "member_casual": "todas as extrações",
    "birth_year": "esquema antigo — até 2021-01",
    "gender": "esquema antigo — até 2021-01",
}

# Colunas numéricas: a apuração registra intervalo (mínimo/máximo).
NUMERICAS = {
    "trip_duration_sec",
    "start_lat",
    "start_lng",
    "end_lat",
    "end_lng",
    "birth_year",
}

# Colunas de texto ordenável (datas/mês em formato ISO): também recebem
# intervalo, não cardinalidade — um "de/até" diz mais do que a contagem de
# valores distintos.
TEXTO_ORDENAVEL = {
    "started_at",
    "ended_at",
    "source_month",
}

# Colunas categóricas ou identificadoras: a apuração registra cardinalidade
# (quantos valores distintos existem), onde um intervalo não diria nada.
CARDINALIDADE_RASTREADA = {
    "ride_id",
    "rideable_type",
    "bike_id",
    "start_station_id",
    "start_station_name",
    "end_station_id",
    "end_station_name",
    "member_casual",
    "gender",
    "source_file",
}


def categoria_periodo(disponibilidade: str) -> str:
    """Reduz o texto de `DISPONIBILIDADE` a um dos três estados de cobertura."""
    if "esquema novo" in disponibilidade:
        return "somente formato novo"
    if "esquema antigo" in disponibilidade:
        return "somente formato antigo"
    return "todas as extrações"
