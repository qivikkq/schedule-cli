# Schedule CLI

Консольная утилита для управления расписанием, фильтрации событий
и анализа занятости.

Итоговый проект по курсу «Программирование на Python».

## Возможности

- Фильтрация событий по категории, дате и длительности.
- Сортировка событий по дате и времени.
- Поиск пересекающихся событий.
- Поиск свободных промежутков между событиями одного дня.
- Группировка событий по датам.
- Подсчёт суммарной длительности событий по категориям.
- Сохранение результатов в JSON.
- Логирование в консоль и файл.

## Структура проекта

```text
schedule-cli/
├── data/
│   └── schedule.json
├── examples/
│   ├── demo_usage.sh
│   └── profile_timeit.py
├── src/
│   └── schedulecli/
│       ├── factories/
│       │   └── transformers.py
│       ├── decorators/
│       │   └── tools.py
│       ├── analyzers/
│       │   └── analyzer.py
│       ├── pipeline/
│       │   └── processor.py
│       ├── logger.py
│       └── __init__.py
├── tests/
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
├── main.py
├── requirements.txt
├── README.md
├── REPORT.md
├── LICENSE
└── .gitignore
```

## Установка

Клонирование репозитория:

```bash
git clone https://github.com/qivikkq/schedule-cli.git
cd schedule-cli
```

Создание виртуального окружения:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Установка зависимостей:

```bash
pip install -r requirements.txt
```

## Формат входных данных

Входной файл представляет собой список событий в формате JSON.

```json
[
    {
        "title": "Лекция",
        "date": "2026-12-28",
        "time": "10:00",
        "duration": 90,
        "category": "учёба"
    }
]
```

| Поле | Тип | Описание |
|---|---|---|
| title | str | Название события |
| date | str | Дата в формате YYYY-MM-DD |
| time | str | Время начала в формате HH:MM |
| duration | int | Продолжительность в минутах |
| category | str | Категория события |

Предполагается, что длительность событий положительная,
а поиск свободных промежутков выполняется в пределах одного дня.

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| -i, --input | Путь к входному JSON-файлу (обязательный) |
| -o, --output | Путь к выходному файлу (по умолчанию data/output.json) |
| -m, --mode | Режим работы: process, analyze, stats (по умолчанию process) |
| --category | Фильтрация по категории |
| --min-duration | Минимальная длительность события в минутах |
| --after-date | Минимальная дата события включительно |
| -v, --verbose | Подробный вывод логов |
| -h, --help | Справка по аргументам |

## Режимы работы

- `process` — фильтрация и сортировка событий.
- `analyze` — поиск пересечений и свободных промежутков.
- `stats` — группировка событий по дням и расчёт статистики.

Перед выполнением выбранного режима применяются указанные фильтры.

## Примеры запуска

Фильтрация по категории:

```bash
python main.py -i data/schedule.json --mode process --category учёба
```

Фильтрация по длительности:

```bash
python main.py -i data/schedule.json --mode process --min-duration 60
```

Анализ расписания:

```bash
python main.py -i data/schedule.json --mode analyze
```

Получение статистики:

```bash
python main.py -i data/schedule.json --mode stats
```

Запуск с подробным логированием:

```bash
python main.py -i data/schedule.json --mode process -v
```

## Логирование

Логи записываются в консоль и файл `data/app.log`.
Поддерживаются уровни DEBUG, INFO, WARNING и ERROR.
Флаг `--verbose` включает вывод DEBUG-сообщений в консоль.

## Юнит-тестирование

Запуск тестов:

```bash
python -m unittest discover tests -v
```

Проверка покрытия кода:

```bash
python -m coverage run --source=src -m unittest discover tests -v
python -m coverage report -m
```

Результаты:

- Всего тестов: 49.
- Успешно пройдено: 49.
- Покрытие кода пакета: 92%.

## Профилирование

Профилирование через cProfile:

```bash
python -m cProfile -s cumulative main.py -i data/schedule.json --mode process
```

Измерение времени выполнения отдельных функций через timeit:

```bash
python -m examples.profile_timeit
```

Подробные результаты профилирования представлены в REPORT.md.

## Автор

Автор: Ладыгина Елизавета

Группа: ИТ-3

Репозиторий: https://github.com/qivikkq/schedule-cli