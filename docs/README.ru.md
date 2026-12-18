# Network Address Planner

[Instructions in English](../README.md)

Распределяет IPv4-подсети внутри заданного блока по числу хостов. Пропускает резерв и показывает свободные диапазоны в виде CIDR-блоков.

## Запуск

Нужен Python 3.10 или новее. Устанавливать библиотеки не нужно. Скачай ZIP через **Code → Download ZIP**, распакуй его и открой терминал в папке с `app.py`.

### Windows (PowerShell)

```powershell
py -3 --version
py -3 app.py examples/sample.json
py -3 app.py examples/sample.json --format html --output report.html
```

Если команды `py` нет, проверь версию через `python --version` и используй `python`.

### Linux и macOS

```bash
python3 --version
python3 app.py examples/sample.json
python3 app.py examples/sample.json --format html --output report.html
```

Открой `report.html` в браузере. Запускать сервер не нужно.

## Что показывает отчёт

В JSON поле `free_subnets` содержит свободные блоки без выделенных и зарезервированных сетей. В HTML видны крупнейший свободный блок и число доступных адресов хостов в нём. CSV содержит таблицу уже рассчитанных подсетей.

По умолчанию результат выводится в терминал в виде JSON. Параметр `--format` поддерживает JSON, CSV, Markdown и HTML, параметр `--output PATH` сохраняет отчёт в файл. Ошибка ввода даёт код 1. Если указан `--strict` и есть замечания, программа вернёт код 2.

## Тесты

Windows: `py -3 -m unittest discover -s tests -v`

Linux и macOS: `python3 -m unittest discover -s tests -v`

Утилита сначала распределяет крупные подсети. Модель рассчитана на обычные IPv4-сети без /31 и /32. Конфигурации на устройства не отправляются.
