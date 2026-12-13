
## Ограничения

- Из анализа исключены строки без `Code` и коды `OWID_*` (регионы, мир, исторические государства), остаются только записи со странами.
- Состав стран с данными меняется по годам, поэтому медиана ВВП на душу населения по годам является учебной сводкой набора, а не мировым показателем и не оценкой причинности.

## Покрытие объединения

Наборы соединяются по `Code + Year` (`how="outer"`, `indicator=True`, `validate="one_to_one"`). Покрытие: `both` = 6581, только население = 48228, только ВВП = 630. Для совместного анализа берётся пересечение (`both`).

Годы различаются, потому что у наборов разный охват: население покрывает намного более длинный период, а данные Всемирного банка о ВВП на душу начинаются позже и есть не для всех стран и лет. Часть пар «страна-год» есть только в одном источнике. `validate="one_to_one"` не даёт незаметно размножить строки.

## График

![Медиана ВВП на душу населения](screenshots/gdp_per_capita.png)

<<<<<<< HEAD
## Подготовка данных

```powershell
New-Item -ItemType Directory -Force data, output
Invoke-WebRequest -Uri "https://ourworldindata.org/grapher/population.csv" -OutFile "data\population.csv"
Invoke-WebRequest -Uri "https://ourworldindata.org/grapher/gdp-per-capita-worldbank.csv" -OutFile "data\gdp_per_capita.csv"
```
=======
## Создание окружения и установка

- `py -m venv .venv`
- `.\.venv\Scripts\Activate.ps1`
- `python -m pip install -e ".[dev]"`

## Подготовка данных

- `New-Item -ItemType Directory -Force data, output`
- `Invoke-WebRequest -Uri "https://ourworldindata.org/grapher/population.csv" -OutFile "data\population.csv"`
- `Invoke-WebRequest -Uri "https://ourworldindata.org/grapher/gdp-per-capita-worldbank.csv" -OutFile "data\gdp_per_capita.csv"`

## Запуск

- `day3-pipeline` (из корня проекта; результаты появятся в `output/`)

## Правила обработки пропусков

Строки с пропуском в `Code`, `Year` или показателе исключаются; пропуски не заполняются нулём. Нулевые и отрицательные значения населения и ВВП исключаются как недопустимые.
>>>>>>> 85fda840b5530dac9d6876d28de4b7df360eaee3
