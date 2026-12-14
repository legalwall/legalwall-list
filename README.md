# LegalWall lists

[Русская версия](README.ru.md)

Address lists for subscriptions in LegalWall. One address per line; subdomains are included.

| File | List in LegalWall | What it holds |
|---|---|---|
| `white-list-ru.txt` | White List | For home internet: the Russian domain zones whole, and Russian services outside them |
| `white-list-ru-mobile.txt` | White List | For mobile internet: Russian sites and services that stay reachable under restrictions |
| `always-blocked-ads-and-telemetry.txt` | Always Blocked | Ad networks and services that collect statistics and telemetry |

Links to subscribe:

- `https://raw.githubusercontent.com/legalwall/legalwall-list/main/white-list-ru.txt`
- `https://raw.githubusercontent.com/legalwall/legalwall-list/main/white-list-ru-mobile.txt`
- `https://raw.githubusercontent.com/legalwall/legalwall-list/main/always-blocked-ads-and-telemetry.txt`

## File names

- Lists of a country: `white-list-<country>.txt` and `black-list-<country>.txt`, where the country is its two-letter code (ISO 3166-1): `white-list-ru.txt`. Lists for mobile internet under restrictions: `white-list-<country>-mobile.txt`.
- Lists for Always Blocked: `always-blocked-<subject>.txt`.

`white-list-ru.txt` is built by `scripts/update-ru.py`.

Both White Lists include the domains of [ru-mobile-whitelist](https://github.com/ancored/ru-mobile-whitelist), MIT License, Copyright (c) 2026 ancored.

`white-list-ru.txt` also includes the domains of [domain-list-community](https://github.com/v2fly/domain-list-community), MIT License, Copyright (c) 2018-2019 V2Ray.
