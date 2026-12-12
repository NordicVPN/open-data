# Nordic VPN Open Data

Открытые наблюдения Nordic VPN по карточкам VPN-клиентов в App Store и истории лимитов ИИ. Каждый снимок содержит дату, ссылки на источники и описание полей.

## VPN-клиенты в российском App Store

В контрольной выборке от 12 декабря 2026 года Apple Lookup вернул ID **Nimb, OneXray, VPNET и AmneziaWG** для российской витрины. ID **Happ и AmneziaVPN** вернулись для витрины США. Наблюдение охватывает шесть выбранных карточек в двух странах. Результаты установки и импорта на iPhone ещё не проверены.

[Таблица, методика и ссылки на Apple](data/ios-storefronts/README.md) · [12 наблюдений в CSV](data/ios-storefronts/observations-2026-12-12.csv) · [Расширенный каталог клиентов Nordic VPN](https://nordic-devs.com/data/vpn-klienty/)

[Реестр источников VPN-клиентов](https://github.com/NordicVPN/vpn-client-sources) связывает ссылки на загрузку с документацией издателей. Для наблюдений на устройстве используйте [карточки ручной проверки VPN на iOS и Android](https://github.com/NordicVPN/vpn-app-testing).

## История лимитов Claude, Codex и Antigravity

В снимке от 11 декабря 2026 года **122 исторические записи**. В каждой строке указан тип события. В наборе есть общие и запасные сбросы, изменения лимитов и анонсы. Запись Codex от 11 декабря в 21:00 UTC помечена как спорная в [таблице уточнений](data/ai-resets/ai-limit-reviews.csv).

[Описание и разбор спорной записи](data/ai-resets/README.md) · [CSV](data/ai-resets/ai-resets.csv) · [JSON](data/ai-resets/ai-resets.json) · [История на сайте Nordic VPN](https://nordic-devs.com/blog/ai-limit-reset/)

## Проверка выгрузок

В [паспорте данных](datapackage.json) описаны типы колонок, ключ наблюдения и источники. Лицензия CC BY 4.0 указана у ресурса истории лимитов. Паспорт использует формат Frictionless Tabular Data Package.

Скачайте архив релиза и запустите `python validate_data.py` в корне. Скрипт работает без сети и дополнительных зависимостей. Он проверяет [SHA-256](SHA256SUMS), заголовки CSV, соответствие строк Apple ссылкам Lookup равенство записей истории лимитов в CSV и JSON и привязку уточнений к исходным строкам.

Для быстрого просмотра App Store используйте фильтр `storefront = RU` и `lookup_status = id_returned`. Для подсчёта общих сбросов используйте типы `global` и `global+banked` после исключения строк с отметкой `disputed` по [примеру в методике](data/ai-resets/README.md#как-считать-общие-сбросы).

[Методика наборов](docs/methodology.md) · [Журнал исправлений и уточнений](docs/corrections.md) · [Сообщить об уязвимости](SECURITY.md)

## Как сослаться и предложить исправление

Укажите Nordic VPN, дату снимка и постоянную ссылку на файл или релиз. Для App Store добавьте ID и витрину. Для лимитов укажите сервис, дату и первоисточник. Условия использования — в [лицензиях наборов](LICENSES.md).

В обращении об исправлении укажите набор, строку, публичный источник и время проверки. Используйте данные, которые можно открыть без входа.

[Открытые данные на сайте Nordic VPN](https://nordic-devs.com/data/)

## English

Nordic VPN publishes dated observations of selected VPN client listings in the Russian and US App Store storefronts and historical public AI-limit events for Claude, Codex and Antigravity. The CSV files are linked above. Storefront observations record Apple Lookup responses. Device installation, subscription import and connection are separate tests.

