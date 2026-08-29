"""Ingestão e unificação da base de viagens do Citi Bike Jersey City.

A fonte ([citibikenyc.com/system-data](https://citibikenyc.com/system-data)) publica um
arquivo `.zip` por mês no bucket S3 `tripdata`, com o prefixo `JC-` identificando os
arquivos de Jersey City (o restante do bucket é o sistema de Nova York). Ao longo dos anos
cobertos aqui, o cabeçalho apareceu em duas grafias do mesmo esquema antigo — Title Case
sem aspas (até ~2017-03) e minúsculas entre aspas (~2017-04 a 2021-01) — e num esquema novo
adotado a partir de 2021-02, que também não numera bicicletas individualmente nem coleta
ano de nascimento e gênero.

Este módulo:

* lista e baixa os arquivos remotos de forma idempotente (`baixar_arquivos`);
* detecta o esquema de cada arquivo pelo cabeçalho — não pela data — e falha alto quando
  não reconhece nenhum dos dois, em vez de deixar colunas vazias silenciosamente
  (`unificar_base`);
* apura, em blocos, o preenchimento e o intervalo/cardinalidade de cada coluna da base já
  unificada (`apurar_estatisticas`, `montar_dicionario`) — consumido por
  `notebooks/00-dicionario-dados.ipynb`.
"""

from __future__ import annotations

import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import pandas as pd

from src import config
from src.data import dicionario as dic

URL_BASE = "https://s3.amazonaws.com/tripdata/"
PREFIXO_JC = "JC-"

_NS = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
_PADRAO_MES = re.compile(r"(\d{6})")


def _normalizar(nome: str) -> str:
    """Reduz um nome de coluna a uma chave comparável entre grafias.

    Remove aspas, espaços e underscores e passa para minúsculas, de modo que
    "Start Station ID", "start station id" e "start_station_id" caiam na
    mesma chave.
    """
    return nome.strip().strip('"').lower().replace(" ", "").replace("_", "")


ESQUEMA_ANTIGO = {
    _normalizar("tripduration"): "trip_duration_sec",
    _normalizar("starttime"): "started_at",
    _normalizar("stoptime"): "ended_at",
    _normalizar("start station id"): "start_station_id",
    _normalizar("start station name"): "start_station_name",
    _normalizar("start station latitude"): "start_lat",
    _normalizar("start station longitude"): "start_lng",
    _normalizar("end station id"): "end_station_id",
    _normalizar("end station name"): "end_station_name",
    _normalizar("end station latitude"): "end_lat",
    _normalizar("end station longitude"): "end_lng",
    _normalizar("bikeid"): "bike_id",
    _normalizar("usertype"): "member_casual",
    _normalizar("birth year"): "birth_year",
    _normalizar("gender"): "gender",
}

ESQUEMA_NOVO = {
    _normalizar("ride_id"): "ride_id",
    _normalizar("rideable_type"): "rideable_type",
    _normalizar("started_at"): "started_at",
    _normalizar("ended_at"): "ended_at",
    _normalizar("start_station_name"): "start_station_name",
    _normalizar("start_station_id"): "start_station_id",
    _normalizar("end_station_name"): "end_station_name",
    _normalizar("end_station_id"): "end_station_id",
    _normalizar("start_lat"): "start_lat",
    _normalizar("start_lng"): "start_lng",
    _normalizar("end_lat"): "end_lat",
    _normalizar("end_lng"): "end_lng",
    _normalizar("member_casual"): "member_casual",
}


def listar_arquivos_remotos(prefixo: str = PREFIXO_JC) -> list[dict]:
    """Lista, paginando pela API do S3, todos os arquivos com o prefixo dado.

    Devolve uma lista de `{"chave": nome_do_arquivo, "tamanho": bytes}`,
    ordenada por nome — que também é a ordem cronológica dos meses.
    """
    arquivos = []
    token = None
    while True:
        params = {"list-type": "2", "prefix": prefixo, "max-keys": "1000"}
        if token:
            params["continuation-token"] = token
        url = f"{URL_BASE}?{urllib.parse.urlencode(params)}"
        with urllib.request.urlopen(url, timeout=30) as resposta:
            raiz = ET.fromstring(resposta.read())

        for item in raiz.findall("s3:Contents", _NS):
            arquivos.append(
                {
                    "chave": item.find("s3:Key", _NS).text,
                    "tamanho": int(item.find("s3:Size", _NS).text),
                }
            )

        truncado = raiz.findtext("s3:IsTruncated", default="false", namespaces=_NS)
        if truncado != "true":
            break
        token = raiz.findtext("s3:NextContinuationToken", namespaces=_NS)

    return sorted(arquivos, key=lambda item: item["chave"])


def _extrair_conteudo_csv(caminho_zip: Path) -> bytes:
    """Devolve o conteúdo do único membro `.csv` útil dentro do zip.

    Vários arquivos do macOS incluem uma cópia espúria em `__MACOSX/`; ela é
    ignorada.
    """
    with zipfile.ZipFile(caminho_zip) as zf:
        membros = [
            nome
            for nome in zf.namelist()
            if nome.lower().endswith(".csv") and "__MACOSX" not in nome
        ]
        if not membros:
            raise ValueError(f"Nenhum .csv encontrado dentro de {caminho_zip.name}")
        return zf.read(membros[0])


def _nome_local_csv(chave_remota: str) -> str:
    """Deriva o nome do CSV extraído a partir da chave remota (o `.zip`).

    O nome interno do membro do zip nem sempre é confiável — pelo menos um
    arquivo da fonte (`JC-201601-citibike-tripdata.csv.zip`) contém um CSV
    internamente truncado (`JC-20161-...csv`, sem o zero). Usar a chave
    remota como nome local mantém `source_file`/`source_month` corretos
    independentemente desse tipo de inconsistência da origem.
    """
    nome = chave_remota[:-4] if chave_remota.lower().endswith(".zip") else chave_remota
    return nome if nome.lower().endswith(".csv") else f"{nome}.csv"


def baixar_arquivos(destino: Path | None = None, forcar: bool = False) -> list[Path]:
    """Baixa e extrai, de forma idempotente, os arquivos mensais do Citi Bike
    Jersey City para `destino` (por padrão, `config.CITIBIKE_JC_RAW_DIR`).

    Um `.zip` já presente com o tamanho que o S3 declara é pulado — reexecutar
    não duplica download nem tráfego de rede. Use `forcar=True` para
    rebaixar tudo (por exemplo, se um arquivo local ficou corrompido).
    """
    destino = Path(destino) if destino else config.CITIBIKE_JC_RAW_DIR
    destino.mkdir(parents=True, exist_ok=True)

    csvs = []
    for item in listar_arquivos_remotos():
        chave, tamanho = item["chave"], item["tamanho"]
        caminho_zip = destino / chave

        precisa_baixar = forcar or not caminho_zip.exists() or caminho_zip.stat().st_size != tamanho
        if precisa_baixar:
            url = URL_BASE + urllib.parse.quote(chave)
            with urllib.request.urlopen(url, timeout=120) as resposta:
                caminho_zip.write_bytes(resposta.read())

        caminho_csv = destino / _nome_local_csv(chave)
        if forcar or not caminho_csv.exists():
            caminho_csv.write_bytes(_extrair_conteudo_csv(caminho_zip))
        csvs.append(caminho_csv)

    return sorted(csvs)


def _mes_da_extracao(nome_arquivo: str) -> str:
    """Extrai o mês `AAAA-MM` do nome do arquivo de origem.

    Usa o primeiro grupo de 6 dígitos encontrado no nome em vez de casar um
    padrão fixo, porque alguns arquivos têm nomes irregulares (espaço no
    lugar de hífen, "citbike" com erro de digitação).
    """
    m = _PADRAO_MES.search(nome_arquivo)
    if not m:
        raise ValueError(f"Não foi possível extrair o mês de origem de {nome_arquivo!r}")
    bruto = m.group(1)
    return f"{bruto[:4]}-{bruto[4:]}"


def _detectar_esquema(colunas_brutas: list[str]) -> dict[str, str]:
    """Decide qual mapa de colunas usar a partir do cabeçalho do arquivo.

    Falha alto quando não reconhece nenhum dos dois esquemas — é a correção
    do bug que motivou este notebook: a primeira versão do script reconhecia
    só uma grafia do cabeçalho antigo e deixava colunas vazias sem erro
    nenhum (ver `notebooks/00-dicionario-dados.ipynb`).
    """
    normalizados = {_normalizar(c) for c in colunas_brutas}
    if _normalizar("ride_id") in normalizados:
        return ESQUEMA_NOVO
    if _normalizar("tripduration") in normalizados:
        return ESQUEMA_ANTIGO
    raise ValueError(f"Esquema de cabeçalho não reconhecido: {colunas_brutas}")


def unificar_base(arquivos: list[Path] | None = None, destino: Path | None = None) -> Path:
    """Lê os CSVs brutos mensais, unifica os dois esquemas de cabeçalho num
    único esquema de 19 colunas e grava tudo em `destino`.

    Colunas que não existem no esquema de um dado mês (`ride_id` no esquema
    antigo, `bike_id` no esquema novo, ...) ficam vazias nesse mês — não
    ausentes. Para o esquema novo, que não publica duração pronta,
    `trip_duration_sec` é calculada como `ended_at − started_at`.

    Reescreve `destino` do zero a cada chamada: idempotente por construção,
    sem lógica de append incremental para manter.
    """
    arquivos = sorted(arquivos) if arquivos else baixar_arquivos()
    destino = Path(destino) if destino else config.BASE_UNIFICADA
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.exists():
        destino.unlink()

    primeiro = True
    for caminho in arquivos:
        bruto = pd.read_csv(caminho, dtype=str, keep_default_na=False)
        mapa = _detectar_esquema(list(bruto.columns))
        bruto.columns = [_normalizar(c) for c in bruto.columns]
        bruto = bruto.rename(columns=mapa)

        unificado = bruto.reindex(columns=dic.COLUNAS, fill_value="")
        unificado["source_file"] = caminho.name
        unificado["source_month"] = _mes_da_extracao(caminho.name)

        sem_duracao = unificado["trip_duration_sec"] == ""
        if sem_duracao.any():
            inicio = pd.to_datetime(unificado.loc[sem_duracao, "started_at"], errors="coerce")
            fim = pd.to_datetime(unificado.loc[sem_duracao, "ended_at"], errors="coerce")
            segundos = (fim - inicio).dt.total_seconds().round()
            unificado.loc[sem_duracao, "trip_duration_sec"] = segundos.map(
                lambda v: "" if pd.isna(v) else str(int(v))
            )

        unificado.to_csv(destino, mode="a", header=primeiro, index=False)
        primeiro = False

    return destino


def apurar_estatisticas(caminho: Path, tamanho_bloco: int = 300_000) -> tuple[dict, int]:
    """Varre `caminho` em blocos de `tamanho_bloco` linhas e apura, para cada
    uma das 19 colunas, o percentual de preenchimento, um exemplo e o
    intervalo (colunas em `dicionario.NUMERICAS`/`.TEXTO_ORDENAVEL`) ou a
    cardinalidade (colunas em `dicionario.CARDINALIDADE_RASTREADA`).

    Lê em blocos porque a base completa é grande demais para carregar como
    texto de uma vez sem risco de memória.
    """
    stats = {
        coluna: {"preenchidos": 0, "exemplo": None, "min": None, "max": None, "uniques": set()}
        for coluna in dic.COLUNAS
    }
    total_linhas = 0

    leitor = pd.read_csv(caminho, dtype=str, keep_default_na=False, chunksize=tamanho_bloco)
    for bloco in leitor:
        total_linhas += len(bloco)
        for coluna in dic.COLUNAS:
            serie = bloco[coluna]
            preenchida = serie[serie != ""]
            info = stats[coluna]
            info["preenchidos"] += len(preenchida)
            if info["exemplo"] is None and not preenchida.empty:
                info["exemplo"] = preenchida.iloc[0]

            if preenchida.empty:
                continue

            if coluna in dic.NUMERICAS:
                valores = pd.to_numeric(preenchida, errors="coerce").dropna()
                if not valores.empty:
                    minimo, maximo = valores.min(), valores.max()
                    info["min"] = minimo if info["min"] is None else min(info["min"], minimo)
                    info["max"] = maximo if info["max"] is None else max(info["max"], maximo)
            elif coluna in dic.TEXTO_ORDENAVEL:
                minimo, maximo = preenchida.min(), preenchida.max()
                info["min"] = minimo if info["min"] is None else min(info["min"], minimo)
                info["max"] = maximo if info["max"] is None else max(info["max"], maximo)
            elif coluna in dic.CARDINALIDADE_RASTREADA:
                info["uniques"].update(preenchida.unique())

    return stats, total_linhas


def montar_dicionario(stats: dict, total_linhas: int) -> pd.DataFrame:
    """Junta a apuração numérica (`apurar_estatisticas`) com os metadados de
    negócio (`dicionario.py`) numa única tabela, uma linha por coluna."""
    linhas = []
    for coluna in dic.COLUNAS:
        info = stats[coluna]
        if coluna in dic.NUMERICAS or coluna in dic.TEXTO_ORDENAVEL:
            detalhe = "" if info["min"] is None else f"de {info['min']} até {info['max']}"
        else:
            detalhe = f"{len(info['uniques'])} valores distintos"

        linhas.append(
            {
                "coluna": coluna,
                "tipo": dic.TIPOS[coluna],
                "descricao": dic.DESCRICOES[coluna],
                "disponibilidade": dic.DISPONIBILIDADE[coluna],
                "pct_preenchido": round(info["preenchidos"] / total_linhas * 100, 2)
                if total_linhas
                else 0.0,
                "exemplo": info["exemplo"] or "",
                "detalhe": detalhe,
            }
        )
    return pd.DataFrame(linhas)
