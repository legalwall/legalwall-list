# Списки LegalWall

[English version](README.md)

Списки адресов для LegalWall и LegalWall Lite.

| Файл | Список в LegalWall | Что в нём |
|---|---|---|
| `white-list-ru.txt` | Белый список | Для домашнего интернета: российские доменные зоны целиком и российские сервисы вне этих зон |
| `white-list-ru-mobile.txt` | Белый список | Для мобильного интернета: российские сайты и сервисы, которые открываются при ограничениях |
| `always-blocked-ads-and-telemetry.txt` | Полная блокировка | Рекламные сети и сервисы, собирающие статистику и телеметрию |

Ссылки для подписки:

- `https://raw.githubusercontent.com/legalwall/legalwall-list/main/white-list-ru.txt`
- `https://raw.githubusercontent.com/legalwall/legalwall-list/main/white-list-ru-mobile.txt`
- `https://raw.githubusercontent.com/legalwall/legalwall-list/main/always-blocked-ads-and-telemetry.txt`

## Как подключить список

- **LegalWall.** Откройте раздел, указанный в таблице, и вставьте ссылку в поле «Адрес списка» на вкладке «Подписки». Список обновляется по расписанию.
- **LegalWall Lite.** Скачайте файл и добавьте его кнопкой «Импортировать…». Список для полной блокировки предназначен только для расширенной версии.

## Формат списка

Список — текстовый файл. Записи разделяются переносом строки, пробелом или запятой. Знак `#` начинает комментарий.

| Запись | Что означает |
|---|---|
| `example.com` | Сайт со всеми поддоменами |
| `.com` | Все сайты доменной зоны |
| `!shop.example.com` | Исключение: сайт с поддоменами не входит в список, хотя в нём есть `example.com` |
| `203.0.113.7`, `203.0.113.0/24` | IP-адрес или диапазон адресов |

Исключения действуют начиная с версии 1.0.1.

## Названия файлов

- Списки страны: `white-list-<страна>.txt` и `black-list-<страна>.txt`, где страна — её двухбуквенный код (ISO 3166-1): `white-list-ru.txt`. Списки для мобильного интернета с ограничениями: `white-list-<страна>-mobile.txt`.
- Списки для полной блокировки: `always-blocked-<тема>.txt`.

`white-list-ru.txt` собирает `scripts/update-ru.py`.

Оба белых списка включают домены [ru-mobile-whitelist](https://github.com/ancored/ru-mobile-whitelist), лицензия MIT, Copyright (c) 2026 ancored.

`white-list-ru.txt` включает также домены [domain-list-community](https://github.com/v2fly/domain-list-community), лицензия MIT, Copyright (c) 2018-2019 V2Ray.
