# История лимитов ИИ: Claude, Codex и Antigravity

Снимок Nordic VPN от **11 декабря 2026 года** содержит **122 записи** об общих сбросах, запасных сбросах, изменениях лимитов и обещаниях. Используйте его, чтобы проверить историю публичных сообщений и сравнить три сервиса по одинаковым типам событий.

[CSV для таблиц](ai-resets.csv) · [JSON для кода](ai-resets.json) · [Паспорт и актуальная история на сайте Nordic VPN](https://nordic-devs.com/blog/ai-limit-reset/)

| Сервис | Записей | Даты строк в этом снимке, UTC |
| --- | ---: | --- |
| Claude | 23 | 28.07.2025 — 10.11.2026 |
| Codex | 79 | 17.09.2025 — 11.12.2026 |
| Antigravity | 20 | 21.05.2026 — 05.12.2026 |

## Как читать данные

- `global` — общий сброс для аудитории, указанной в источнике. `global+banked` — общий сброс вместе с запасным.
- `banked` — запасной сброс, который пользователь применяет самостоятельно.
- `limit_change` — изменение размера или правил лимита. `promised` — анонс будущего сброса.
- `date` и `time_utc` — дата и время записи в историческом источнике. Они могут совпадать с моментом публичного сообщения и отличаться от времени появления квоты у пользователей. Пустое время означает, что точное время не зафиксировано.
- `source` ведёт к публичной записи или публикации, `confidence` хранит исходную оценку Nordic. Две записи без ссылки сохранены как часть истории. Ссылки и уровни уверенности позволяют выбрать записи для независимой проверки.
- `trigger` содержит причину, если она отмечена в истории. `until` — указанный срок действия, если известен. `note_ru` и `note_en` — краткие описания Nordic.

Этот архив описывает публично отмеченные события. Чтобы узнать время личного сброса, проверьте лимиты в своём аккаунте. [Лимиты Claude](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work) · [Лимиты Codex](https://learn.chatgpt.com/docs/pricing)

## Уточнение по Codex на 12 декабря

В исходном снимке строка Codex от 11 декабря в 21:00 UTC помечена как `global`. Сопоставление по ссылке показывает, что в это время вышел анонс, а сообщение о завершении появилось 12 декабря в 04:09 UTC. Повторная сверка через официальный X oEmbed подтвердила формулировки обоих первичных постов. Даты относятся к публикациям. Время начисления квоты и охват аудитории в них не указаны. [Свидетельства в журнале уточнений](../../docs/corrections.md#12-декабря-2026--строка-codex-от-11-декабря). В выгрузках сохранены исходная строка и её ссылка. Для подсчёта подтверждённых событий по этому снимку рассматривайте эту строку как спорную. [Пост 11 декабря](https://x.com/thsottiaux/status/2131494304573215049) · [Пост 12 декабря](https://x.com/thsottiaux/status/2131602423676641488) · [Разбор первого поста в Retro AI Tracker](https://retroaitracker.com/codex-resets/2026-12-11-reset-announced) · [Хронология Codex Reset](https://codex-reset.com/timeline)

## Как считать общие сбросы

[Таблица уточнений](ai-limit-reviews.csv) использует общий ключ `service, date, time_utc, source` с CSV и JSON. Поле `evidence_url` ведёт к сообщению, которое понадобилось для уточнения. Для подсчёта общих сбросов по снимку исключите строки с `review_status = disputed`, затем отберите `type = global` и `type = global+banked`. Такой итог описывает классификацию в выгрузке с учётом опубликованных уточнений.

Из корня распакованного архива:

```python
from collections import Counter
import csv
from pathlib import Path

root = Path("data/ai-resets")
event_key = ("service", "date", "time_utc", "source")

with (root / "ai-limit-reviews.csv").open(encoding="utf-8", newline="") as stream:
    disputed = {
        tuple(row[field] for field in event_key)
        for row in csv.DictReader(stream)
        if row["review_status"] == "disputed"
    }

with (root / "ai-resets.csv").open(encoding="utf-8-sig", newline="") as stream:
    totals = Counter(
        row["service"]
        for row in csv.DictReader(stream)
        if row["type"] in {"global", "global+banked"}
        and tuple(row[field] for field in event_key) not in disputed
    )

print(dict(totals))
```

## Как сослаться

Nordic VPN. «История лимитов ИИ: Claude, Codex и Antigravity», снимок от 11 декабря 2026 года. [Исходный набор на сайте Nordic VPN](https://nordic-devs.com/blog/ai-limit-reset/).

Выгрузки Nordic доступны по [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Укажите Nordic VPN, дату снимка, ссылку на исходный набор и ваши изменения, если они есть. Сохраняйте ссылки на источники отдельных наблюдений.
