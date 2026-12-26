#!/bin/bash

# Справка
python main.py --help

# Сортировка без фильтрации
python main.py -i data/schedule.json --mode process

# Фильтрация по категории
python main.py -i data/schedule.json --mode process --category учёба

# Фильтрация по длительности
python main.py -i data/schedule.json --mode process --min-duration 90

# Фильтрация по дате
python main.py -i data/schedule.json --mode process --after-date 2026-12-29

# Комбинирование фильтров
python main.py -i data/schedule.json --mode process --category учёба --min-duration 90

# Поиск пересечений и свободных промежутков
python main.py -i data/schedule.json --mode analyze

# Получение статистики
python main.py -i data/schedule.json --mode stats

# Указание выходного файла и подробное логирование
python main.py -i data/schedule.json -o data/output.json --mode process -v