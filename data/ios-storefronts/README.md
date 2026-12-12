# VPN-клиенты в App Store России и США

12 декабря 2026 года в 13:35 МСК Apple Lookup вернул для российской витрины карточки Nimb, OneXray, VPNET и AmneziaWG. Точные идентификаторы Happ и AmneziaVPN вернулись только при запросе витрины США. Срез охватывает шесть выбранных карточек.

| Приложение | App Store ID | Россия (RU) | США (US) |
| --- | --- | --- | --- |
| Nimb | 6835415042 | 1.2.1 | 1.2.1 |
| OneXray | 6745748773 | 26.12.1 | 26.12.1 |
| VPNET | 6756558545 | 1.425 | 1.425 |
| Happ | 6504287215 | ID не вернулся | 6.5.0 |
| AmneziaVPN | 1600529900 | ID не вернулся | 5.1.1 |
| AmneziaWG | 6478942365 | 3.1.4 | 3.1.4 |

У Amnezia отдельные карточки AmneziaVPN и AmneziaWG. В российском запросе результат по каждой карточке различался, поэтому в выгрузке они идут отдельными строками. [AmneziaVPN в Apple Lookup RU](https://itunes.apple.com/lookup?id=1600529900&country=ru) · [AmneziaWG в Apple Lookup RU](https://itunes.apple.com/lookup?id=6478942365&country=ru)

## Как повторить наблюдение

Откройте [CSV с 12 наблюдениями](observations-2026-12-12.csv) и перейдите по `source_url` нужной строки. В ответе Apple проверьте точное совпадение `trackId` с `app_store_id`. Все запросы этого среза вернули HTTP 200. При совпадении ID в CSV указана версия из ответа, при отсутствии ID поле версии пустое. Время записано в UTC. [Описание Apple Lookup](https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/iTuneSearchAPI/LookupExamples.html)

`id_returned` означает, что запрос по указанной витрине вернул точный ID. `id_not_returned` — что в этом ответе совпадения не было. Для вывода об удалении нужны предыдущий положительный снимок и повторная проверка отсутствия. Установку, обновление, импорт профиля и подключение на iPhone в этом срезе не проверяли.

Для ссылки на снимок укажите Nordic VPN, дату 12.12.2026 и строку с нужным App Store ID и витриной.
