# Dicionário de dados — Citi Bike Jersey City

Base: `citibike_jc_unified.csv` · 6.799.804 linhas · 19 colunas.

| coluna | tipo | descricao | disponibilidade | pct_preenchido | exemplo | detalhe |
|---|---|---|---|---|---|---|
| source_file | texto | Nome do arquivo mensal de origem (ex.: JC-202209-citibike-tripdata.csv) — rastreia cada linha até a extração que a gerou. | todas as extrações | 100.0 | JC-201509-citibike-tripdata.csv | 131 valores distintos |
| source_month | texto (AAAA-MM) | Mês da extração de origem, no formato AAAA-MM, derivado do nome do arquivo. | todas as extrações | 100.0 | 2015-09 | de 2015-09 até 2026-07 |
| ride_id | texto (identificador) | Identificador único da viagem no esquema novo. Não existe no esquema antigo. | esquema novo — a partir de 2021-02 | 74.96 | 121DD7DD23CB1335 | 5097102 valores distintos |
| rideable_type | categórico | Tipo de bicicleta (classic_bike, electric_bike, docked_bike). Só existe no esquema novo. | esquema novo — a partir de 2021-02 | 74.96 | docked_bike | 3 valores distintos |
| bike_id | texto (identificador, legado) | Identificador da bicicleta física usada na viagem. Só existe no esquema antigo — o esquema novo não numera bicicletas individualmente. | esquema antigo — até 2021-01 | 25.04 | 24722 | 3117 valores distintos |
| started_at | data-hora | Data e hora de início da viagem, em horário local (Trip Duration/Start Time no esquema antigo, started_at no novo). | todas as extrações | 100.0 | 2015-09-21 14:53:16 | de 2015-09-21 14:53:16 até 2026-07-31 23:53:58.578 |
| ended_at | data-hora | Data e hora de término da viagem, em horário local (Stop Time no esquema antigo, ended_at no novo). | todas as extrações | 100.0 | 2015-09-21 14:54:17 | de 2015-09-21 14:54:17 até 2026-07-31 23:57:44.663 |
| trip_duration_sec | inteiro | Duração da viagem em segundos. Copiada diretamente no esquema antigo (Trip Duration); calculada como ended_at − started_at para linhas do esquema novo, que não publica esse campo. | todas as extrações | 100.0 | 61 | de -3463 até 20260211 |
| start_station_id | texto (identificador) | Identificador da estação de origem. | todas as extrações | 100.0 | 3185 | 533 valores distintos |
| start_station_name | texto | Nome da estação de origem. | todas as extrações | 100.0 | City Hall | 482 valores distintos |
| start_lat | float | Latitude da estação de origem. | todas as extrações | 100.0 | 40.7177325 | de 40.678334066666665 até 40.8639433 |
| start_lng | float | Longitude da estação de origem. | todas as extrações | 100.0 | -74.043845 | de -74.10809908333333 até -73.9411734 |
| end_station_id | texto (identificador) | Identificador da estação de destino. | todas as extrações | 99.69 | 3185 | 1229 valores distintos |
| end_station_name | texto | Nome da estação de destino. | todas as extrações | 99.72 | City Hall | 1017 valores distintos |
| end_lat | float | Latitude da estação de destino. | todas as extrações | 99.82 | 40.7177325 | de 0.0 até 40.92 |
| end_lng | float | Longitude da estação de destino. | todas as extrações | 99.82 | -74.043845 | de -74.23 até 0.0 |
| member_casual | categórico | Tipo de usuário. Esquema novo publica member/casual; esquema antigo publica Subscriber/Customer no mesmo campo — os dois vocabulários convivem sem tradução (ver achado sobre rótulo divergente em docs/entendimento-dados.md). | todas as extrações | 99.99 | Subscriber | 4 valores distintos |
| birth_year | inteiro (legado) | Ano de nascimento declarado pelo usuário. Só existe no esquema antigo — o esquema novo não coleta esse dado. | esquema antigo — até 2021-01 | 24.65 | 1975 | de 1887.0 até 2004 |
| gender | categórico (legado, 0/1/2) | Gênero autodeclarado, codificado como 0 (não informado), 1 (masculino) ou 2 (feminino). Só existe no esquema antigo. | esquema antigo — até 2021-01 | 25.04 | 1 | 3 valores distintos |
