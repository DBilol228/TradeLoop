# TradeLoop — техническая документация и аудит

**Срез: 1 декабря 2026 года, Asia/Dushanbe.** Описывается текущий код, а не предполагаемая версия TradeLoop 2.0.

> Обновление после аудита: добавлены [споры по обменам](docs/technical/DISPUTES.md), ревизия `05d0ac6c9d71`. Основной текст и выгрузки ниже сохраняют срез до этой функции (`55409bfb527f`); актуальное описание новых API, таблицы и правил находится в дополнении.

> 03.12.2026: реализованы [AI-поиск, MultiSwap, черновики по фото и расходы AI](docs/technical/AI_MULTISWAP_RU.md), миграция `d3a901bc472e`. Основной аудит ниже остаётся историческим срезом; новые таблицы и API описаны в дополнении.

## Как пользоваться документацией

Этот документ объясняет устройство системы. Его обязательные приложения содержат точные технические контракты:

- [Все 15 таблиц: поля, типы, defaults, ограничения, индексы, ERD, фактическая PostgreSQL-схема и миграции](docs/technical/DATABASE.md).
- [Все 73 API-операции: параметры, модели запросов/ответов, коды, исходные обработчики](docs/technical/API.md).
- [Схематические примеры запросов и ответов для всех API-операций](docs/technical/API_EXAMPLES.md).
- [Инвентаризация 92 файлов: функции, классы, строки, хеши и граф установленных зависимостей](docs/technical/INVENTORY.md).
- [Дословные примеры кода: JWT, блокировки, FairTrade, matching, upload и отзывы](docs/technical/CODE_EXAMPLES.md).
- [OpenAPI в JSON](docs/technical/openapi.json).
- [Обезличенные факты аудита](docs/technical/audit_evidence.json).

Изучены Python backend, ORM, Pydantic, миграции, frontend, тесты, конфигурации и зависимости. Фактическая БД проверена через каталог PostgreSQL в транзакции **READ ONLY**. Строки пользователей, писем и других бизнес-таблиц не выгружались. `.env`, JWT, пароли, API-ключи и почтовые адреса пользователей в документы не включены.

Код, настройки и БД при этом аудите не изменялись. Тесты не запускались: backend-тесты, хотя и изолированы, создают временную схему и выполняют записи. Установленные версии и метаданные читались без установки/обновления пакетов. Реальные SMTP/Groq не вызывались. Покрытие, нагрузка, восстановление backup и production-доступность не измерялись.

Номера строк относятся к этому срезу. `#L` может не поддерживаться локальным Markdown-просмотрщиком: номер дополнительно указан в подписи ссылки. «Реализовано» означает наличие пути в коде, а не доказанную безошибочность всех случаев.

## Оглавление

1. [Общая информация](#s1)
2. [Технологический стек](#s2)
3. [Архитектура](#s3)
4. [Структура проекта](#s4)
5. [База данных](#s5)
6. [Функциональности](#s6)
7. [Зависимости](#s7)
8. [Кеширование и Redis](#s8)
9. [Фоновые задачи](#s9)
10. [AI и MCP](#s10)
11. [API](#s11)
12. [Безопасность](#s12)
13. [Асинхронность и производительность](#s13)
14. [Frontend](#s14)
15. [Интеграции](#s15)
16. [DevOps и запуск](#s16)
17. [Тестирование](#s17)
18. [Качество и аудит](#s18)
19. [Масштабирование](#s19)
20. [Рекомендации](#s20)
21. [Словарь](#s21)
22. [Итоговая оценка](#s22)

<a id="s1"></a>
## 1. Общая информация

**TradeLoop** — площадка обмена товарами, транспортом и недвижимостью. Пользователь публикует вещь, указывает примерную стоимость и предпочтения, находит чужую вещь и предлагает свою взамен. Система помогает найти вариант, согласовать предложение и отметить завершение. Она не обеспечивает физическую передачу, оплату или юридическую перерегистрацию имущества.

Целевая аудитория, следующая из предметной области: частные владельцы вещей, машин и недвижимости. Подтверждённого исследования рынка в репозитории нет. Основные модули: accounts, каталог, файлы, обмены, подбор, уведомления, переписка, репутация, жалобы, администрирование и AI.

| Роль | Возможности | Ограничения |
|---|---|---|
| Гость | Каталог, фильтры, карточки, публичные профили/отзывы, сравнение стоимости | Нет личных списков и записывающих действий |
| Активный пользователь | Свой профиль, объявления/фото, избранное, предложения, чат, отзывы, жалобы, помощник | Только разрешённые собственные объекты и свои обмены |
| Администратор | Дополнительно категории, блокировки, модерация, статистика, решения по жалобам | Нет автоматического доступа к чужой переписке; нельзя заблокировать себя |
| Заблокированный аккаунт | Публичная часть как гость | Защищённые API отклоняют его JWT с 403 |

**Реализовано:** регистрация/JWT, recovery/verification, три типа объявлений, фото, поиск/фильтры/пагинация, обмены 1:1 с резервами, SmartSwap, FairTrade, уведомления, текстовый чат, отзывы, жалобы на объявления, админка, три языка, две темы и AI tools.

**Частично:** production-инфраструктура; надёжная email-доставка; чат без вложений/голоса/WebSocket; репутация без обжалования; модерация без споров по обменам; безопасность без общего anti-abuse; тестирование без полной цепочки реального frontend+API+провайдеры.

**Запланировано, но не реализовано:** MultiSwap, ChainSwap, встречные предложения, Wishlist, сохранённые поиски, споры, TrustScore, AI listing creator/translation/vision, семантический поиск, платежи и мобильное приложение. Документ `TradeLoop_2.0_Analysis.md` содержит предложения, а не отчёт о внедрении.

<a id="s2"></a>
## 2. Технологический стек

Версии подтверждены чтением окружения: **Python 3.13.15**, **PostgreSQL 18.7**. Для браузерных стандартов HTML/CSS/JS отдельная пакетная версия не фиксируется. Версии production-ОС/браузера и текущая доступность модели провайдера не подтверждались.

| Технология / версия | Что это, как работает и зачем нужна | Где и с чем взаимодействует | Обоснование / альтернативы |
|---|---|---|---|
| Python 3.13.15 | Язык сервера, моделей и проверок; аннотации читаются Pydantic/ORM | Все Python-модули | Единый понятный стек; Go/Java/TypeScript |
| FastAPI 0.165.0 | ASGI-framework: HTTP routing, зависимости, validation, OpenAPI | main, routers, schemas, Uvicorn | Удобен для типизированного API; DRF/Flask |
| Starlette 1.10.0 | HTTP/ASGI-основа и инфраструктура ответов/статики | Под FastAPI, StaticFiles, BackgroundTasks, TestClient | Транзитивный фундамент; прямой Starlette |
| Uvicorn 0.54.0 `[standard]` | HTTP-сервер, вызывающий ASGI-приложение | CLI → app.main:app | Соответствует FastAPI; Hypercorn/Daphne |
| PostgreSQL 18.7 | Реляционная БД с транзакциями, constraints и row locks | SQLAlchemy/psycopg, 15 прикладных таблиц | Резервы требуют согласованности; MySQL/MariaDB |
| SQLAlchemy 2.1.9 | ORM и конструктор параметризованного SQL; Session отслеживает изменения | models, routers, services | Явные сложные запросы/транзакции; SQLModel/Django ORM |
| psycopg 3.3.9 `[binary]` | Драйвер протокола PostgreSQL под ORM | URL postgresql+psycopg → PostgreSQL | Нативный драйвер; asyncpg для async-стека/pg8000 |
| Alembic 1.20.1 | Версионирует структуру через upgrade/downgrade | database/migrations, Base.metadata | Воспроизводимость схемы; ручные SQL migrations |
| Pydantic 2.14.4 | Проверяет типы/ограничения и формирует DTO/JSON | schemas, tools, Settings, FastAPI | Меньше ручных ошибок; msgspec/ручная validation |
| pydantic-settings 2.16.3 | Загружает типизированные настройки из env/.env | core/config → БД/JWT/SMTP/Groq | Единая точка конфигурации; environs |
| email-validator 2.4.0 | Проверяет EmailStr; не подтверждает владение адресом | account/user schemas | Стандартная библиотека проверки; framework validators |
| PyJWT 2.15.1 | Подписывает/проверяет JWT | security, auth, Depends | Компактный access-token; Authlib/серверные сессии |
| pwdlib 0.4.2 + argon2-cffi 25.1.0 | Медленно хеширует пароль и сверяет его | register/login/reset | Не хранит открытый пароль; scrypt/bcrypt |
| python-multipart 0.0.34 | Разбирает form-urlencoded/multipart uploads | Login form, UploadFile | Требуется формам FastAPI; JSON login/отдельное upload API |
| Pillow 13.0.0 | Декодирует, проверяет и пересохраняет пиксели | uploads → media | Проверка содержимого файла; pyvips |
| HTTPX 0.28.1 | HTTP-клиент с timeouts/errors | Groq и TestClient | Один транспорт; requests/aiohttp |
| Playwright 1.65.2 | Управляет Chrome для UI-проверок | tests/check_* | Формы и адаптивность; Cypress |
| unittest / stdlib | Assertions, fixtures, mocks | tests/test_* | Достаточно для текущего набора; pytest |
| HTML/CSS/JavaScript | DOM, layout, формы, fetch, hash routing | app/static → API | Нет сборщика/лишнего runtime; React/Vue/Svelte |
| Groq API / LLM | Возвращает текст или запрос tool | assistant.py ↔ HTTPX/SQL tools | Помощь по актуальному каталогу; другой API/локальная LLM |
| SMTP/TLS / smtplib | Передаёт email почтовому серверу | account_email → Gmail/другой SMTP | Recovery/verification; email HTTP API |
| Локальная файловая система | Байты фото и приватные .eml | media / .local/mail | Простота локального запуска; S3/MinIO |
| Google Fonts / Manrope | Внешняя загрузка типографики | index.html → браузер | Общий стиль; локальный шрифт |

Redis, Celery, RabbitMQ, Kafka, Docker, Nginx-конфигурации, MCP, LangChain, LangGraph, OpenAI SDK, React/Next/TypeScript и mobile frameworks не обнаружены. Установленный `websockets` — extra Uvicorn, а не свидетельство WebSocket-чата.

<a id="s3"></a>
## 3. Архитектура

Это **модульный монолит**: одно FastAPI-приложение обслуживает API и статические файлы. Слои: HTTP handlers → services → ORM → PostgreSQL. Routers также содержат SQL и предметные проверки: это практическая Layered Architecture, не строгая Clean Architecture/DDD. Отдельного Repository Pattern нет; ORM Session используется напрямую. MVC/MVT в классическом виде нет: сервер отдаёт JSON, браузер строит HTML, шаблонизатора Django/Jinja нет.

```mermaid
flowchart TB
    U[Пользователь] --> B[HTML CSS JS SPA]
    B -->|HTTP и fetch Bearer| A[Uvicorn + FastAPI]
    A --> R[APIRouter + Pydantic]
    A --> ST[StaticFiles: static и media]
    R --> DI[Depends: get_db / get_current_user / require_admin]
    DI --> ORM[SQLAlchemy Session]
    R --> S[Services: trading matching uploads account AI]
    S --> ORM
    ORM --> DR[psycopg и pool]
    DR --> DB[(PostgreSQL)]
    S --> F[Локальные изображения]
    S --> BG[BackgroundTasks]
    BG --> M[SMTP TLS или private outbox]
    S -->|HTTPX HTTPS| G[Groq LLM]
    G -->|tool_calls| T[Python allowlist tools]
    T --> ORM
```

Depends разрешает дерево зависимостей и повторно использует их в рамках запроса. `get_db` создаёт Session и закрывает её в finally; commit остаётся ответственностью обработчика/сервиса. `get_current_user` получает эту Session, проверяет JWT и users; `require_admin` надстраивает роль.

Используются Service Layer, DTO, Unit-of-Work-подобное поведение Session; инструмент AI выбирается из allowlist (strategy-подобный dispatch). JS-модули IIFE изолируют память и экспортируют `window.tradeLoop*`. Формальной инфраструктуры event bus/domain events нет.

### Полный цикл запроса

Нажатие accept → delegated listener workspace.js → api добавляет Bearer → fetch PATCH → FastAPI routing/validation → auth dependency → process_trade → SELECT FOR UPDATE → изменения/уведомление → commit → TradeResponse → JSON → render. Недостаточно скрыть кнопку: сервер проверяет всё заново.

```mermaid
sequenceDiagram
    participant UI as Браузер
    participant API as FastAPI
    participant AUTH as get_current_user
    participant S as process_trade
    participant DB as PostgreSQL
    UI->>API: PATCH /trades/id/accept + Bearer
    API->>AUTH: Проверка sub exp ver активности
    AUTH->>DB: SELECT users
    API->>S: actor, trade_id, action
    S->>DB: SELECT trade FOR UPDATE
    S->>DB: SELECT listings ORDER BY id FOR UPDATE
    alt Обе вещи available
        S->>DB: UPDATE reserved / accepted, INSERT notification
        API->>DB: COMMIT
        API-->>UI: 200 TradeResponse
    else Конфликт или запрет
        API->>DB: ROLLBACK
        API-->>UI: 403 / 404 / 409
    end
```

<a id="s4"></a>
## 4. Структура проекта

```text
tradeloop/
├── app/
│   ├── main.py                 # Сборка приложения, routers, static/media, /
│   ├── core/
│   │   ├── config.py           # Settings из env/.env
│   │   └── security.py         # Argon2, JWT, права доступа
│   ├── database/
│   │   ├── base.py             # Общая DeclarativeBase
│   │   ├── database.py         # URL, Engine, SessionLocal, get_db
│   │   └── migrations/        # env.py, шаблон Mako, revisions
│   ├── models/                # SQL-таблицы, constraints, relationships
│   ├── schemas/               # Pydantic запросы, ответы, validators
│   ├── routers/               # HTTP-модули предметных областей
│   ├── services/
│   │   ├── trading.py         # Состояния обмена, резервы, FairTrade
│   │   ├── matching.py        # SmartSwap по правилам
│   │   ├── notifications.py   # INSERT в ту же транзакцию
│   │   ├── uploads.py         # Проверка и пересохранение изображений
│   │   ├── assistant.py       # Groq и read-only tools
│   │   ├── account_tokens.py  # Ссылки, хеши, expiry, лимиты
│   │   └── account_email.py   # .eml / SMTP
│   ├── static/
│   │   ├── index.html         # Оболочка, CSS/JS, SVG symbols
│   │   ├── workspace.js       # API, routing, views, формы, S
│   │   ├── i18n.js            # Словарь EN/RU/TG
│   │   ├── assistant.js       # Окно ИИ, AbortController, память
│   │   ├── account.js         # Recovery и verification формы
│   │   ├── chat.js            # Polling, messages, read, drafts
│   │   ├── reviews.js         # Отзывы, rating, форма
│   │   ├── reports.js         # Жалобы и admin решения
│   │   ├── *.css              # Общий дизайн и стили модулей
│   │   └── assets/            # Изображения интерфейса
│   └── media/                 # Runtime-фото; не исходный код
├── tests/
│   ├── test_backend.py        # API+PostgreSQL, конкурентность
│   ├── test_account.py        # Outbox/SMTP mock/cooldown
│   ├── test_assistant.py      # HTTPX mock/errors/limits
│   ├── check_frontend.py      # Обёртка браузерного сценария
│   ├── check_full_frontend.py # Матрица экранов и MockAPI workflows
│   └── check_reports_frontend.py # Изолированные report-формы
├── design/                    # Материалы дизайна и происхождение sample-фото
├── requirements.txt           # Прямые pinned зависимости
├── alembic.ini                # Пути и logging миграций
├── .env.example               # Шаблон без реальных секретов
├── .gitignore                 # .env/.venv/кеши/private outbox
├── README.md                  # Запуск и возможности
├── PROJECT_DESCRIPTION_RU.md   # Предметное описание
├── TradeLoop_2.0_Analysis.md   # Предложения по развитию
└── docs/technical/            # Приложения к этому документу
```

Каждый значимый файл и каждый Python-символ перечислен в [инвентаризации](docs/technical/INVENTORY.md). `models/__init__.py` регистрирует все модели через imports для metadata/Alembic. Остальные init обозначают пакеты. `migrations/env.py` связывает Engine/Base с Alembic и включает сравнение типов/defaults; Mako — шаблон файла revision. Расположение routers/schemas/models разделяет транспортный контракт, SQL-структуру и обработку HTTP, но services пока не покрывает всю бизнес-логику.

<a id="s5"></a>
## 5. База данных

**Подтверждено:** PostgreSQL 18.7; 15 прикладных таблиц + alembic_version; head `55409bfb527f`. [DATABASE.md](docs/technical/DATABASE.md) раскрывает каждое поле, SQL-тип, NULL, PK/FK, ORM/server default, CHECK/UNIQUE/индексы, реальную схему и **полную ERD**. Это отдельный обязательный раздел документации, а не замена анализу моделей чтением README.

| Таблица | Назначение и связи |
|---|---|
| users | Аккаунт, права, email, hashes/expiry ссылок, версия access sessions |
| categories | Направления products/vehicles/properties; 1:N subcategories/listings/preferences |
| subcategories | N:1 category; опциональная ссылка из listing/preference |
| listings | Владелец, категория, содержание, сумма, город, состояние |
| listing_images | N:1 listing; пути файлов, cascade |
| listing_preferences | N:1 listing; category/subcategory/condition желаемого обмена |
| product_details | PK=FK listing_id; марка/модель товара |
| vehicle_details | PK=FK listing_id; характеристики транспорта |
| property_details | PK=FK listing_id; площадь/этажи/комнаты |
| trades | Два пользователя + две вещи, статус и подтверждения |
| favorites | Связующая M:N users↔listings, UNIQUE пары |
| notifications | Пользователь, тип события, optional trade |
| trade_messages | Trade, sender, текст, client UUID, read_at |
| reviews | Trade, author/recipient, score/comment, UNIQUE trade/author |
| reports | Reporter, optional listing, title snapshot, решение/ответ/admin |

Shared PK у details реализует 1:0..1: у вещи максимум одна запись каждого конкретного detail-типа. «Ровно один из трёх типов» проверяют ListingCreate и create_listing, а не SQL cross-table constraint. Нельзя назвать такую связь 1:N из-за самого FK: здесь FK одновременно primary key.

ORM `cascade="all, delete-orphan"` работает при изменении коллекций/удалении через ORM. DB `ON DELETE CASCADE` действует и при прямом SQL. `SET NULL` сохраняет report без удалённой вещи и notification без удалённого trade. Таблицы trades/reviews имеют ограничивающие ссылки: вещь из истории нельзя безусловно удалить, handler переводит FK conflict в 409. Строки фото удаляются каскадно, но файлы — отдельным Python-кодом: ACID БД не охватывает файловую систему.

Резервирование блокирует trade, затем обе вещи в порядке ID; после ожидания состояния перепроверяются. Это защищает от двух accept одной вещи. Notifications пишутся в той же Session и commit. Идемпотентный confirm не создаёт новое завершение повторно. Create offer не имеет универсального idempotency key.

UNIQUE защищает username/email, category name/slug, subcategory внутри category, favorite user/listing, message trade/sender/client_id, review trade/author, report listing/reporter. Nullable listing_id в reports после удаления вещи может повторяться как NULL — нормальная семантика обычного PostgreSQL UNIQUE.

Оптимизации: selectinload images/preferences, joinedload author, COUNT/AVG/GROUP BY в SQL. FK сам по себе не создаёт индекс PostgreSQL: полный список индексов смотрите в приложении. Подстрочный icontains не превращается автоматически в быстрый полнотекстовый поиск; для больших данных исследуются pg_trgm/GIN/FTS после EXPLAIN. EXPLAIN ANALYZE/нагрузка не запускались.

Целостность частично прикладная: согласованность category/subcategory не защищена составным FK; role — строка, а не enum/CHECK; соответствие recipient завершённому trade проверяет API. Обычный ORM default отличается от server_default: прямой SQL должен заполнять обязательные поля без серверного значения. Сверка имён/NULL в приложении автоматическая, все реальные типы/defaults/ограничения опубликованы отдельно; это не заявление о полном семантическом тождестве схемы и моделей.

<a id="s6"></a>
## 6. Функциональности и бизнес-процессы

### 6.1. Аккаунт, вход и профиль

[app/routers/auth.py:15 (`register`)](app/routers/auth.py#L15) проверяет занятость username/email, хеширует пароль и создаёт users с обычной ролью ORM default. UNIQUE ловит гонку двух регистраций → 409. Вход [app/routers/auth.py:44 (`login`)](app/routers/auth.py#L44) принимает **form-urlencoded**, проверяет username/Argon2/is_active, возвращает JWT. Неверные данные → 401, блокировка → 403. Название OAuth2PasswordRequestForm не означает наличие внешнего Google OAuth.

UserResponse исключает password_hash и hashes одноразовых ссылок. Публичная схема не возвращает email. [app/routers/users.py:25 (`update_my_profile`)](app/routers/users.py#L25) блокирует пользователя, применяет только переданные поля, ловит уникальные коллизии. Изменение email сбрасывает verification и обе группы ссылок; пароль повторно не запрашивается. Аватар проходит pipeline изображений, старый файл удаляется после commit.

### 6.2. Recovery и подтверждение email

Account router предоставляет forgot-password/reset-password/request-email-verification/verify-email. Verification запрашивается из Settings, не обязательно для входа/публикации. Для несуществующей почты forgot-password возвращает такое же тело, как для существующей. Это уменьшает явную enumeration, но не доказывает полную неразличимость по времени.

[app/services/account_tokens.py:42 (`issue_token`)](app/services/account_tokens.py#L42) создаёт token_urlsafe(32), хранит SHA-256 токена и expiry в users. Открытый токен находится в письме. Consume блокирует строку, проверяет цель/срок/активность и удаляет hash после успеха. Reset устанавливает Argon2 нового пароля и повышает token_version, отзывая старые JWT. Verify устанавливает is_email_verified. Хеш случайной ссылки SHA-256 и медленный хеш пароля Argon2 решают разные задачи.

| Механизм | Default / ограничение | Ошибка и побочный эффект |
|---|---|---|
| Verify link | 24 часа, настройка 1–72 | Invalid/expired/reused → 400 |
| Reset link | 30 минут, настройка 1–60 | Новый пароль 8–128 символов |
| IP/action | 20 за 15 минут | 429, process-local |
| Email/action | 3 за 15 минут, пауза 60 секунд | Ключ содержит хеш casefold email |
| Local mail | .local/mail/*.eml | Не раздаётся StaticFiles |
| SMTP | TLS, timeout 12 секунд | Warning без secrets; нет durable retry |

Token находится в fragment `/#/...`: GET страницы не передаёт fragment серверу. Подтверждающий POST передаёт его в JSON. После успеха JS очищает fragment через replaceState. Повторная выдача заменяет прежнюю ссылку той же цели. Изменение email инвалидирует ссылки к старому адресу; reset также удаляет verification tokens.

```mermaid
sequenceDiagram
    participant U as Пользователь
    participant API as Account router
    participant DB as Users
    participant BG as BackgroundTasks
    participant M as SMTP или outbox
    U->>API: POST forgot-password(email)
    API->>API: Проверить config и rate limit
    API->>DB: FOR UPDATE + hash(token), expiry, COMMIT
    API-->>U: Общее сообщение запроса ссылки
    API->>BG: deliver_account_email
    BG->>M: Письмо с одноразовой ссылкой
    U->>API: POST reset-password(token, password)
    API->>DB: Проверить hash/expiry FOR UPDATE
    API->>DB: Argon2, ver+1, очистка tokens, COMMIT
    API-->>U: Пароль изменён
```

### 6.3. Категории, публикация и редактирование

Categories публично читаются, создаются/меняются/удаляются админом. Slug ограничен тремя типами. Подкатегория принадлежит category. Удаление использованных записей останавливается checks/FK и даёт 409. Миграции не импортируют автоматически sample-каталог.

[app/routers/listings.py:104 (`create_listing`)](app/routers/listings.py#L104) проверяет category/subcategory и соответствие detail slug, назначает owner из JWT. Title 3–150, description 10–10000, value неотрицательная Numeric(14,2). Exactly one detail проверяет schema validator. Машина: year ≤ текущий год+1, mileage≥0, engine_volume>0. Недвижимость: area>0, допустимые комнаты/этажность. Полные валидаторы и DTO раскрыты в API-приложении.

[app/routers/listings.py:41 (`get_owned_listing`)](app/routers/listings.py#L41) разрешает менять только свои available/paused. Reserved/traded не редактируются и не удаляются. Обычная пауза обратима владельцем, is_admin_paused запрещает ему снять административную паузу. ListingUpdate не меняет тип/категорию.

[app/static/workspace.js:303 (`submitListing`)](app/static/workspace.js#L303) посылает последовательно core PATCH, detail PATCH, preferences PATCH, upload. Это несколько транзакций: ошибка после первой операции может оставить частичное сохранение; JS выставляет partial. Единый экран редактора не означает единую атомарную серверную команду.

### 6.4. Изображения и файлы

До 10 фото на listing; каждый файл до 5 MiB и 20 млн пикселей. [app/services/uploads.py:13 (`save_image`)](app/services/uploads.py#L13) читает ограниченный объём, распознаёт JPEG/PNG/WebP по содержимому, загружает изображение, создаёт RGB/RGBA и пересохраняет. Это безопаснее доверия filename/MIME; новый объект не переносит исходные метаданные автоматически. Полного аудита EXIF/ICC/ориентации для всех форматов не проводилось. Thumbnail/resizing pipeline отсутствует.

Имя UUID, расширение по формату, в БД только media URL. Upload при ошибке rollback очищает созданные файлы; delete после commit удаляет старые. Авария между DB и disk может оставить orphan — нужна сверка storage. Media URL публичен, поэтому этот storage нельзя без изменений использовать для приватных доказательств спора. Аватары используют тот же pipeline.

### 6.5. Каталоги, поиск и похожие вещи

/listings фильтрует available по тексту, category/subcategory/city/condition/value, характеристикам товара/машины/недвижимости. Sort — allowlist; min>max → 422; SQL параметризован, autoescape сохраняет смысл спецсимволов поиска. /products,/vehicles,/properties join нужную detail-таблицу и category.slug: это не независимые сервисы.

Limit/offset ограничены схемой; total считается отдельно; ID даёт дополнительный стабильный порядок. Similar выбирает чужие available по категории, подкатегории, городу и близости суммы. Публичный get_listing ищет по ID без проверки available/активности владельца: пауза не равна запрету просмотра по прямой ссылке. Фильтрация объявлений заблокированных владельцев неодинакова в каталогах/AI/matching — риск согласованности политики.

### 6.6. Избранное и уведомления

Favorite уникален user/listing, user_id берётся из JWT. Список/удаление ограничены текущим пользователем; FK каскадно очищает ссылки при удалении вещи. Initialize загружает максимум 100 favorites в S.saved: отметки интерфейса могут быть неполными при большем наборе.

[app/services/notifications.py:4 (`create_notification`)](app/services/notifications.py#L4) добавляет запись в переданную Session, без отдельного commit и без очереди. Trade events create/accept/reject/cancel/confirm/complete уведомляют нужного участника; complete — обоих. Это DB notifications, не email/push. Чат имеет собственные unread counts. Создание reviews/reports не отправляет Notification автоматически. Read/list/count ограничены user_id.

### 6.7. Обмены 1:1 и FairTrade

Предлагать можно свою available вещь на чужую available вещь активного получателя. Create не резервирует сразу, поэтому возможны конкурирующие pending offers. Accept/reject — receiver; cancel pending — sender. [app/services/trading.py:66 (`process_trade`)](app/services/trading.py#L66) блокирует trade и две вещи, повторно проверяет status; accept резервирует обе. Первое confirm не завершает обмен; второе переводит status=completed, вещи=traded, записывает completed_at и уведомляет обоих.

```mermaid
flowchart LR
    P[pending] -->|receiver accept + locks| A[accepted / reserved]
    P -->|receiver reject| R[rejected]
    P -->|sender cancel| C[cancelled]
    A -->|одно confirm| A
    A -->|оба confirm| D[completed / traded]
```

Повторное confirm безопасно возвращает уже достигнутое состояние. Owner_id автоматически не переписывается: система хранит историю, не регистрирует право собственности. Нет принятой отмены/таймера/спора для accepted — резерв может зависнуть. Факт подтверждения на сайте не доказывает передачу вещи.

FairTrade [app/services/trading.py:171 (`compare_values`)](app/services/trading.py#L171): difference=abs(v1−v2), percentage=difference/max(v1,v2)×100, closeness≈100−percentage. Для обеих нулевых оценок closeness=100. Decimal сохраняет точность. Это арифметика оценок владельцев, без рыночной базы, платежей и ML.

### 6.8. SmartSwap

[app/services/matching.py:35 (`find_matches`)](app/services/matching.py#L35) проверяет собственную available вещь, загружает available кандидатов иных владельцев с preferences/images. Нужна взаимная совместимость category/subcategory. Базовые 55 баллов, до 20 за сумму, 15 за совпадение city после strip/casefold, 10 за удовлетворение condition в обе стороны. Condition участвует в бонусе, не всегда жёстко исключает кандидата. Пустые preferences означают открытость. Результат сортируется по score↓, difference↑, ID↓ и обрезается limit. Все кандидаты сначала проходят Python — потенциальная нагрузка O(N) памяти/оценки и O(N log N) сортировки, не измеренная пропускная способность.

### 6.9. Текстовый чат

[app/routers/messages.py:14 (`participant_trade`)](app/routers/messages.py#L14) закрывает чужую переписку даже от админа. Active participants читают/пишут после закрытия обмена; blocked не проходит auth, отправка заблокированному второму участнику запрещена. Body 1–2000 после strip. Client UUID вместе с trade/sender — ключ идемпотентности: одинаковый retry возвращает существующее (200), новое сообщение 201, изменение body старого ключа 409.

GET отдаёт последние 50 хронологически; before_id/after_id листают историю. Through_id read update ограничен своим trade и чужими непрочитанными. Read_at одно, потому что второй участник один. [app/static/chat.js:69 (`poll`)](app/static/chat.js#L69) выполняет polling раз в 3 секунды, unread раз в 10; hidden-вкладка пропускается. Read отправляется при видимой области около конца списка. Drafts в памяти сбрасываются при смене аккаунта; неуспешный send оставляет текст. Нет WebSocket/вложений/typing/deletion.

### 6.10. Отзывы и рейтинг

[app/routers/reviews.py:16 (`create_review`)](app/routers/reviews.py#L16) требует completed trade и участие, вычисляет второго человека сервером. UNIQUE trade/author запрещает повтор. Rating строго integer 1–5, comment optional≤2000, пустой становится null. Передать recipient самому нельзя: extra=forbid. Public user_reviews возвращает items/total/average/limit/offset; AVG по всем отзывам, не по странице. При отсутствии average=null, UI «—». Автор представлен публичной схемой без email. Update/delete/обжалование отсутствуют.

### 6.11. Жалобы и модерация

[app/routers/reports.py:16 (`create_report`)](app/routers/reports.py#L16) принимает reason 10–2000, запрещает собственную вещь, блокирует listing и проверяет уникальность listing/reporter. Хранит title snapshot. /reports/mine показывает только свои обращения. Admin list фильтрует status; [app/routers/reports.py:37 (`decide_report`)](app/routers/reports.py#L37) принимает resolved/dismissed и response 5–2000, сохраняет admin/time, повторное решение → 409. Публичного списка жалоб нет.

Report не скрывает listing автоматически: модерация отдельным endpoint. После удаления вещи остаются title и NULL listing_id. Спор по trade, доказательства и обсуждение решения не внедрены. Reports UI проверен изолированно, его интеграция слабее полноценных workflow остальных модулей — см. аудит.

### 6.12. Админка и оформление

Администратор управляет категориями/активностью, не блокирует себя. Moderation работает только с available/paused; reserved/traded защищены. Statistics SQL считает аккаунты/объявления/типы/сделки и GROUP BY популярных категорий, не DAU/retention/финансы. UI поддерживает EN/RU/TG, light/dark, анимацию и media queries; это адаптивный сайт, не мобильное приложение. AI описан отдельно в разделе 10.

<a id="s7"></a>
## 7. Библиотеки и инструменты

requirements.txt фиксирует **14 прямых строк** зависимостей, включая test-only Playwright. Это не полный lock транзитивных версий. В окружении 43 дистрибутива; их версии и все Requires-Dist находятся в [INVENTORY](docs/technical/INVENTORY.md). Для каждой прямой технологии назначение/применение/альтернативы приведены в разделе 2. Дополнительная классификация:

| Зависимость | Реальное назначение / способ использования | Не следует делать вывод |
|---|---|---|
| FastAPI, SQLAlchemy, psycopg, Pydantic, PyJWT, pwdlib, Pillow, HTTPX | Прямые imports: Depends/select/model_validate/jwt.decode/Image.open/Client.post | Все установленные функции библиотек не обязательно используются |
| Alembic, Uvicorn | Прямые CLI-инструменты эксплуатации | Не требуют import в каждом handler |
| Playwright | Прямой test-only инструмент, sync_playwright/channel=chrome | Не нужен для обслуживания API |
| email-validator, python-multipart | Прямо задекларированы, вызываются через EmailStr/формы FastAPI | Отсутствие явного import не делает их ненужными |
| starlette, anyio | ASGI, ответы, threadpool, конкурентная инфраструктура | Не отдельный микросервис |
| pydantic_core, annotated-types, typing-inspection, typing_extensions | Валидация и работа с type hints | Не самостоятельная бизнес-функция |
| annotated-doc | Аннотационная документация framework | Не генератор пользовательских статей |
| argon2-cffi, argon2-cffi-bindings, cffi, pycparser | Backend Argon2/FFI под pwdlib | Не шифрование БД целиком |
| psycopg-binary | Бинарная реализация драйвера | Не вторая БД |
| httpcore, h11, certifi, idna | HTTP transport, HTTP/1.1, CA, доменные имена | Не отдельные external integrations |
| dnspython | DNS-возможности email-validator | Не гарантия существования ящика и не SMTP |
| python-dotenv | Чтение env через settings | Не secret vault |
| Mako, MarkupSafe | Шаблон revision Alembic | Не HTML-rendering сайта |
| click | CLI Uvicorn/инструментов | Не чат-команды приложения |
| httptools, watchfiles, PyYAML, websockets | Extras Uvicorn standard: parser/reload/config/protocol | Не наличие YAML deploy и WebSocket endpoints |
| greenlet | Инфраструктура SQLAlchemy/Playwright | Не доказательство async ORM |
| tzdata | Данные часовых зон | Не отдельный time-service |
| opentelemetry-api | Установлен, явного tracer/exporter setup не найдено | Мониторинг не считается внедрённым |
| pip | Установка пакетов | Не runtime feature сайта |

Значимые stdlib: pathlib (пути), secrets/uuid (случайные значения), hashlib (token hash), datetime/Decimal (время/точные суммы), smtplib/ssl/email (почта), threading.Lock/deque/time.monotonic (лимиты), unittest/mock/tempfile (проверки). Их версия следует Python.

pyproject.toml/poetry.lock/uv.lock, package.json/package-lock, Dockerfile/compose и CI manifests в исследованном checkout не найдены. Нельзя описывать несуществующие scripts, контейнеры или очереди как настроенные. Версии requirements и installed metadata опубликованы отдельно; глобальную доступность этих версий в публичном package registry аудит не проверял.

<a id="s8"></a>
## 8. Redis, кеширование и управление состоянием

**Redis не используется:** нет клиента, URL, Redis keys/TTL, broker или session store. Реальные механизмы:

| Состояние | Где | Срок / инвалидация |
|---|---|---|
| Access JWT | sessionStorage вкладки | exp на сервере, logout/401/reset удаляет на клиенте |
| Тема/язык | localStorage | До смены/очистки браузера |
| S.cache | JS Map карточек | Нет TTL; delete после собственных изменений/выхода |
| Categories/saved/filter/tab | JS объект S | initialize/refresh и текущая вкладка |
| AI turns/messages | Замыкание assistant.js | Ограниченный контекст, сброс при account switch |
| Chat/review drafts | Map в памяти | Сброс при смене аккаунта, reload теряет черновик |
| AI/account rate limits | Lock + dict/deque процесса | Очистка по времени при запросах; restart обнуляет |
| Сообщения/read/notifications | PostgreSQL | Постоянные записи, не cache |

Кеш экономит запросы, но изменения другим пользователем могут не появиться до refresh/инвалидации. Write endpoints всё равно перепроверяют статус под lock, поэтому устаревший UI не даёт права принять занятую вещь. Несколько workers имеют независимые лимиты/Maps. Shared rate limiter потребует Redis или другого атомарного хранилища; сейчас это рекомендация. Сценарий отказа Redis неприменим к текущему приложению.

<a id="s9"></a>
## 9. Celery и фоновые задачи

Celery/Beat/broker/result backend отсутствуют. Используется **FastAPI BackgroundTasks** для email: callback запускается после HTTP-ответа в том же приложении, синхронную работу обслуживает инфраструктура Starlette. Это не durable task queue и не независимый worker — [документация FastAPI](https://fastapi.tiangolo.com/tutorial/background-tasks/).

| Работа | Триггер | Действие | Ошибка / результат |
|---|---|---|---|
| deliver_account_email | Forgot/verification request | Создать .eml либо TLS/login/send SMTP | HTTP уже возвращён; Exception → общий warning, без retry/result record |
| create_notification | Trade action | Добавить DB Notification | **Не фон:** та же транзакция обмена |
| JS polling | Видимая вкладка и timer | Получить messages/unread | **Не серверный worker:** остановится при закрытии браузера |

```mermaid
flowchart TD
    A[Проверка запроса] --> B[Записать hash и expiry]
    B --> C[COMMIT]
    C --> D[Вернуть HTTP 200]
    D --> E[BackgroundTasks callback]
    E --> F{Delivery}
    F -->|local| G[Private .eml]
    F -->|smtp| H[TLS login send_message]
    H -->|Ошибка| I[Обезличенный warning]
    H -->|Успех| J[Callback завершён]
```

Crash между commit и callback теряет письмо, хотя token уже выдан. Нет backoff, dead-letter, периодической очистки outbox, мониторинга доставки. Возможное улучшение — DB transactional outbox в одной транзакции + отдельный worker с idempotency; raw action token в очереди потребует защищённого хранения и срока удаления.

<a id="s10"></a>
## 10. AI, LLM, Tool Calling и MCP

Groq вызывается через HTTPX по `https://api.groq.com/openai/v1/chat/completions`. Совместимость имени пути не означает использование OpenAI API/SDK. Default `GROQ_MODEL=qwen/qwen3.8-27b` — **строка конфигурации из кода**, не доказательство текущей доступности модели. Её реальная доступность/стоимость заново не проверялась, фактическое секретное окружение не публикуется.

[app/services/assistant.py:199 (`answer_question`)](app/services/assistant.py#L199) формирует system prompt: язык, правила обмена, запрет write, требование актуальных tools, недоверие к инструкциям внутри объявлений. Контекст: до 10 categories, 80 subcategories, 10 сообщений client history, запрос и непроверенный listing_id страницы. History не источник прав.

| Tool | Аргументы | Действие | Защита / лимит |
|---|---|---|---|
| search_listings | query/city/category/subcategory/value | SQL-фильтрация каталога | Available + active owner, до 6 |
| my_listings | Пустой объект | Последние свои вещи | User.id только с сервера, до 6 |
| listing_details | listing_id | Данные и description до 1600 | Available либо собственное, активный владелец |
| exchange_matches | listing_id | Вызов SmartSwap | Собственная available вещь, фильтрация активности |
| compare_listings | Два listing_id | Разность/близость указанных сумм | Обе доступны actor, не оценка рынка |

[app/services/assistant.py:98 (`ListingTools`)](app/services/assistant.py#L98) выполняет только известные имена TOOL_MODELS. Аргументы валидируются отдельными Pydantic extra=forbid. Модель не получает SQL executor, Session, credentials или возможность выполнить Python. Локальный код делает SELECT и отправляет JSON tool result обратно LLM. Протокол tool use описан [Groq](https://console.groq.com/docs/tool-use/overview).

```mermaid
sequenceDiagram
    participant UI as assistant.js
    participant API as Assistant API
    participant LLM as Groq
    participant TOOL as ListingTools
    participant DB as PostgreSQL
    UI->>API: message history language + Bearer
    API->>API: auth / configured / chat_slot
    API->>LLM: system + history + tool schemas
    LLM-->>API: tool_calls(name, arguments)
    API->>TOOL: validate + execute allowlist
    TOOL->>DB: Проверенный SELECT
    DB-->>TOOL: Объявления
    TOOL-->>API: Минимальный JSON
    API->>LLM: tool result
    LLM-->>API: Ответ текстом
    API-->>UI: answer + проверенные карточки
```

Ограничения: 8 запросов/60 секунд/user/process, 1 активный запрос/user, максимум 4 rounds и 4 calls в ответе; последний round без tools. Temperature 0.3, max_completion_tokens 1000, до 18 references, наружу до 12 карточек, answer до 6000 символов. HTTPX timeout=20/connect=5; deadline 65 секунд проверяется **между** calls, не жёстко прерывает текущий. UI AbortController ждёт до 90 секунд; отмена fetch не гарантирует остановку sync server call.

Ошибки: key→503, model unavailable→503, rate→429, timeout→504, transport/malformed→502. Сырые provider errors с credentials не возвращаются. follow_redirects=False предотвращает автоматическую пересылку запроса с Authorization на redirect URL.

Память AI — browser closure, не DB. **Embeddings/vector DB/RAG pipeline отсутствуют.** SQL retrieval через tools использует актуальные данные, но не равен внедрённому семантическому поиску. Нет AI vision, price model, обучения на истории или автоматической записи результатов модели в объявления.

**MCP в приложении отсутствует.** В общем MCP host содержит client, который общается с MCP server через transport; server публикует tools/resources/prompts. Ни такого server/client, ни transport settings/discovery в TradeLoop нет. Инструменты среды разработки, читающие проект, не являются интеграцией сайта. Для текущих пяти функций прямой локальный dispatch проще отдельного протокола.

Prompt injection ограничивается инструкциями и серверной allowlist/permissions, но один prompt не гарантирует корректность LLM. Tools не прикладывают account email/password/JWT; однако секрет, который пользователь сам напишет в message, уйдёт провайдеру. Стоимость контролируется грубыми лимитами, без persist token usage/денежного бюджета/отчётов качества. Актуальные тарифы и retention Groq не подтверждались.

<a id="s11"></a>
## 11. API и endpoints

**Полный справочник:** [API.md](docs/technical/API.md). Для всех 73 method/path указаны source function/строка, доступ, Path/Query параметры, обязательность, min/max/default/enum, request/response schemas и коды OpenAPI, явные ошибки, вызываемые функции и реальный код. Все `$ref` раскрываются в разделе schemas того же файла. Это позволяет проверить не только названия routes, но и конкретные изменения/таблицы внутри implementation.

| Группа | Основные адреса | Данные / доступ |
|---|---|---|
| Auth/account | /auth/register, login, me и account actions | Users/JWT/письма |
| Users | /users/me, avatar, /users/id, /listings | Свой профиль / публичный профиль |
| Categories | /categories, /subcategories | Public read / admin write |
| Listings | /listings, /products, /vehicles, /properties | Каталог, CRUD, detail/preferences/status/images |
| Trading | /trades, /trades/compare/a/b, /matches/id | Свои обмены/подбор; сравнение публичное |
| Personal | /favorites, /notifications | Только свои записи |
| Chat | /chat/unread, /trades/id/messages, /read | Только участники |
| Reputation | /trades/id/reviews, /users/id/reviews | Свой обмен / public reviews |
| Reports | /listings/id/reports, /reports/mine, /admin/reports | Автор обращения / admin |
| Admin | /admin/users, listings, trades, statistics | require_admin |
| AI | /assistant/status, /assistant/chat | Активный пользователь |

API не имеет собственного /v1 префикса; внешний Groq /openai/v1 не относится к маршрутам сайта. /listings/mine объявлен до динамического ID. Системные GET /, /docs, /redoc, /openapi.json и StaticFiles /static,/media публичны и описаны отдельно в приложении.

Коды: 400 предметный запрет/невалидный файл; 401 вход/JWT; 403 права/blocked; 404 нет объекта или участия; 409 уникальность/status conflict; 413 размер; 422 schema/range; 429 лимит; 502/503/504 интеграции; 500 непредвиденный сбой. FastAPI OpenAPI автоматически не перечисляет все HTTPException из вложенных services — поэтому справочник дополнен исходными реализациями, а динамические проверки объяснены выше.

Ответы неоднородны: каталоги items/total/limit/offset, личные списки часто массивы, reviews имеют average_rating, unread — total+map, chat — cursor-пачки. detail ошибки может быть строкой или массивом validation errors. Централизованного error-code envelope/request ID нет.

### Примеры (условные ID и данные, не реальные секреты)

```http
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=demo_user&password=example-password
```

```json
{"access_token":"<JWT из ответа login>","token_type":"bearer"}
```

```http
POST /listings
Authorization: Bearer <JWT>
Content-Type: application/json
```

```json
{"title":"Фотоаппарат для обмена","description":"Исправен, есть следы использования.","category_id":1,"estimated_value":"350.00","city":"Душанбе","condition":"used","preferences":[],"product":{"brand":"Example","model":"Camera"}}
```

Сначала получите реальные IDs /categories; пример 1 условный. Decimal может сериализоваться строкой для точности. Для транспорта/жилья передаётся соответствующий detail вместо product.

```http
POST /trades/42/messages
Authorization: Bearer <JWT>
Content-Type: application/json

{"body":"Когда удобно обсудить передачу?","client_id":"123e4567-e89b-42d3-a456-426614174000"}
```

```json
{"id":101,"trade_id":42,"sender_id":7,"body":"Когда удобно обсудить передачу?","created_at":"2026-12-01T10:00:00Z","read_at":null}
```

```http
POST /trades/42/reviews
Authorization: Bearer <JWT>
Content-Type: application/json

{"rating":5,"comment":"Вещь соответствовала описанию."}
```

```http
POST /listings/12/reports
Authorization: Bearer <JWT>
Content-Type: application/json

{"reason":"Описание не соответствует фотографиям."}
```

Upload listing — multipart поле files (повторяемое), avatar — file; login — form-urlencoded; остальные примеры JSON. Forgot-password: email+language, не пароль; reset: token+new_password. Авторизационные IDs/roles определяет сервер, их нельзя подставить в body ради расширения прав.

<a id="s12"></a>
## 12. Авторизация и безопасность

Authentication устанавливает личность, Authorization разрешает действие. [app/core/security.py:39 (`get_current_user`)](app/core/security.py#L39) проверяет JWT signature/exp/sub, тип ver, текущую users.token_version и активность. [app/core/security.py:76 (`require_admin`)](app/core/security.py#L76) проверяет роль. Дополнительно действуют owner/participant/user filters — RBAC без object policy был бы недостаточен.

Default HS256 и 30 минут. Payload содержит sub/exp/ver, не секреты: JWT подписан, **не зашифрован**. Legacy token без ver считается версией 0. Refresh tokens/endpoint обновления отсутствуют. Logout очищает sessionStorage и UI, не отзывает уже скопированный JWT; reset повышает version и отзывает старые. Verification email не повышает роль.

OAuth2PasswordRequestForm — формат login, не реализация внешнего Google OAuth. Cookies с автоматической авторизацией не используются. Bearer явно ставит JS; чужой сайт не прикрепляет его автоматически как cookie, что меняет CSRF-модель. Но XSS на текущем origin может читать sessionStorage. Нет специального CORS/CSRF/CSP middleware; same-origin штатный UI не требует CORS. Публичность docs сама по себе не является доказанной уязвимостью.

SQLAlchemy параметризует значения, sort берётся из allowlist. h() экранирует пользовательский текст в HTML-шаблонах, assistant выводит textContent; media URL ограничен допустимым шаблоном. Это хорошая основа, но не формальное доказательство отсутствия всех XSS/SQLi. Upload проверяет реальные пиксели/формат, random filenames и лимиты; файлы публичны по ссылке.

SecretStr скрывает repr Groq/SMTP ключей, не шифрует env. DB_PASSWORD/SECRET_KEY обычные str. hide_input_in_errors снижает раскрытие ValidationError, но не защищает от логирования Settings целиком. Gitignore не удаляет секрет, ранее попавший в git history; история на секреты при этом аудите не сканировалась. В отчёт реальные credentials не включены.

Risks: login/register без rate limit, чувствительная смена email без повторного пароля, неодинаковая visibility policy, per-process limits, публичные media, отсутствие production hardening/backup. Точные места/приоритеты/примеры — раздел 18. Проверки доступа реализованы сервером; скрытие кнопок лишь UX.

<a id="s13"></a>
## 13. Асинхронность и производительность

Большинство handlers — обычные def с sync Session/psycopg. FastAPI запускает sync handlers/dependencies в worker threadpool, а не блокирует ими основной event loop — [официальная документация](https://fastapi.tiangolo.com/async/). Но обычная функция, вызванная внутри async handler, автоматически в поток не переносится.

Uploads async из-за UploadFile.read/close, однако SQL, Pillow decode/convert/save и disk write синхронны. Большая картинка может задерживать loop. Нужны run_in_threadpool/worker с корректной отдельной Session и короткой DB-транзакцией, а не простое добавление await к sync-функции.

Concurrency — несколько ожидающих запросов, parallelism — реальное параллельное исполнение (например, процессы). HTTPX Client в AI синхронный и занимает thread. Между SELECT и окончанием долгих LLM rounds request Session может удерживать транзакцию/соединение. JS AbortController прекращает ожидание клиента, но не обязательно работу провайдера на сервере.

Engine имеет pool_pre_ping=True; размеры/timeout pool явно не выбраны, действуют defaults реализации. Session не предназначена для одновременного использования потоками — [SQLAlchemy Session Basics](https://docs.sqlalchemy.org/en/20/orm/session_basics.html). HTTP request получает свою Session; concurrent tests создают отдельные подключения.

Возможные узкие места: все кандидаты SmartSwap в памяти; substring search; COUNT; lazy relationships; per-row HTTP tradeItems; chat polling; клиент HTTPX на каждый AI request; большие исходные фото без thumbnails; полная перерисовка DOM. Это статический прогноз, не измеренные p95/RPS. План: измерить запросы/SQL/latency → N+1 → EXPLAIN/индексы → payload/media → изоляция slow tasks → масштабирование.

<a id="s14"></a>
## 14. Frontend и интерфейс

Vanilla SPA: index.html содержит main/header/footer/dialogs/SVG, defer scripts; словарь и модули подключаются до workspace. Нет JSX, React components/hooks, Redux/Zustand, Axios и сборщика Node. Цвета заданы CSS variables тем, media queries адаптируют layout, шрифт Manrope загружается извне с fallback.

[app/static/workspace.js:71 (`route`)](app/static/workspace.js#L71) разбирает hash, [app/static/workspace.js:453 (`render`)](app/static/workspace.js#L453) выбирает view и использует version против устаревших ответов. Hash routes: home/catalog/listing/profile/login/register, account actions, dashboard/my-listings/settings/favorites/create/edit/trades/offer/notifications/matches/admin/reports. Сервер получает /, браузер сам рисует страницу — не нужен reverse-proxy fallback всех hash URL.

S хранит user/categories/saved/cache/filter/tab/page/editor. [app/static/workspace.js:40 (`api`)](app/static/workspace.js#L40) ставит Bearer/Content-Type, fetch, JSON и Error.status; 401 очищает токен. ProtectedView/loginGate не заменяют серверную политику. Формы проверяются HTML required/min/max и Pydantic. Суммы в UI форматируются Intl, расчёты точных значений — Decimal на backend.

i18n хранит массив EN/RU/TG; неизвестный ключ идёт в translationMissing и выявляется browser tests. Смена языка не переводит автоматически пользовательское описание: AI Translator отсутствует. Тема/язык в localStorage, access JWT в sessionStorage, drafts в памяти. Account/chat/review/assistant синхронизируют state с account ID; reports не имеет столь же развитого lifecycle.

```mermaid
flowchart TD
    C[Кнопка или hashchange] --> R[route и render version]
    R --> G{Нужен login?}
    G -->|Нет user| L[loginGate]
    G -->|Разрешён UI| F[api и fetch]
    F --> S[Backend policy + SQL]
    S -->|JSON| V[view: h / textContent]
    S -->|Ошибка| E[Переведённое сообщение]
    V --> D[main.innerHTML]
    D --> M[mount chat/reviews и polling]
```

Есть labels/aria-live/dialog/native controls, но полного screen-reader/keyboard/contrast-аудита нет. SEO ограничено hash/client rendering. PWA/service worker/offline/mobile app отсутствуют. Upload previews через object URL требуют lifecycle очистки — улучшение для длительных сессий.

<a id="s15"></a>
## 15. Сторонние интеграции

| Интеграция | Поток и настройка | Безопасность / ограничение |
|---|---|---|
| Groq | Settings key/model → HTTPX HTTPS → completion/tools | Allowlist, timeouts, sanitized errors; текущая квота/цена не проверена |
| Gmail/SMTP | Host/port/security/user/password/from → TLS/login/send_message | TLS context; credentials только сервер; нет durable retry |
| Google Fonts | Browser → внешний CSS/font | Зависимость от внешнего CDN; возможна локальная поставка |
| Media | PostgreSQL URL + локальный файл → StaticFiles | Публичный доступ, ограничения upload; не приватный cloud storage |

APP_BASE_URL задаёт ссылки, не Host header клиента. Для smtp вне localhost check_delivery требует HTTPS; starttls/ssl используют ssl.create_default_context. Gmail app password хранится в .env и не выводится в UI/документ. Сведения пользователя о работающих recovery/verification — подтверждение его ручной проверки, не новая сетевая проверка аудитора.

Платежей, SMS, Telegram, mobile push, webhooks, S3/MinIO и Google OAuth callback нет. Design sample source records описывают происхождение иллюстраций, не runtime API поиска фотографий.

<a id="s16"></a>
## 16. DevOps и инфраструктура

### Реально существующий контур

Есть ASGI entrypoint, requirements, env template, DB connection и Alembic. Нет Docker/Compose, Nginx configs, systemd/service unit, CI manifests, health endpoints, monitoring exporters, automatic backup/restore. Стандартные logger/Uvicorn/Alembic выводят сообщения; structured JSON/correlation IDs/log rotation/alerts не настроены.

alembic.ini задаёт script_location и logging; env.py импортирует models/Base, берёт Engine/URL из Settings и сравнивает types/server defaults. Credentials не нужно писать в ini. Online выполняет транзакции на Engine, offline формирует миграционный SQL. Initial 0001_users создаёт users: на пустой БД нужен upgrade, не безусловный stamp. Пустая bd2a4820a00a содержит pass. Полная цепочка в DATABASE.md.

### Локальная установка — инструкция, не выполненные аудитом команды

```powershell
cd "C:\Users\user\Desktop\FastAPI\Week 3\tradeloop"
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
# Только если своего .env ещё нет:
Copy-Item .env.example .env
```

Создайте PostgreSQL database и пользователя, заполните DB_HOST/PORT/NAME/USER/PASSWORD и сильный SECRET_KEY. Не перезаписывайте рабочий .env примером. Имя БД задаётся настройкой, не обязано магически совпадать с названием проекта. pgAdmin — GUI к PostgreSQL, приложение использует psycopg независимо от открытого pgAdmin.

```powershell
python -m alembic upgrade head
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

/ — сайт, /docs — Swagger. --reload только development. JS/CSS после изменения может требовать Ctrl+F5. Миграции создают схему, не sample users/listings. Категории нужны для публикации, первый admin безопасно назначается оператором: отдельного CLI bootstrap пока нет, не следует открывать role в регистрации.

Email default local пишет .local/mail; smtp требует provider settings и APP_BASE_URL. Groq необязателен: без ключа остальные функции остаются доступны. Никаких реальных паролей в README/командах общего доступа.

### Production: предлагаемый путь, не готовая конфигурация

```mermaid
flowchart LR
    C[Браузер HTTPS] --> N[Предлагаемый TLS reverse proxy]
    N --> U[Managed Uvicorn без reload]
    U --> P[(PostgreSQL private network)]
    U --> V[Persistent media]
    U --> G[Groq HTTPS]
    U --> M[SMTP TLS]
    P --> BK[Предлагаемые backup и restore tests]
```

1. Выбрать сервер/ОС/домен/DNS/proxy/TLS/storage/SMTP и владельца эксплуатации. Эти параметры не заданы: точный проверенный production deploy из существующих файлов невозможен.
2. Выдать отдельной app-role минимальные DB-права; миграционной роли DDL отдельно; ограничить сеть PostgreSQL.
3. Установить Python/venv/dependencies, безопасно передать env и создать persistent media с минимальными правами. Private outbox не публиковать.
4. Сделать проверенный backup, изучить migration и применить upgrade одним release-job, а не всеми workers одновременно.
5. Запустить `python -m uvicorn app.main:app --host 127.0.0.1 --port 8000` под менеджером процессов с restart/log policy. Это только команда приложения, service unit ещё нужно написать.
6. Настроить proxy HTTPS, trusted forwarded headers, body/time limits, security headers. Не доверять X-Forwarded-For от любого клиента.
7. Перед несколькими workers решить shared limits/media/outbox; иначе бюджеты и файлы расходятся.
8. Добавить readiness, logging/metrics/alerts/disk quotas и smoke checks. Внешний Groq не должен определять готовность базового каталога.
9. Настроить PostgreSQL+media backups, шифрование/retention и restore drill в отдельной среде. RPO/RTO не определены.

Gunicorn отсутствует; его нельзя считать уже настроенным. Обратный `alembic downgrade` может удалить таблицы/данные: rollback приложения не равен безопасному rollback схемы. pg_dump/pg_restore требуют роли, версии клиента, пути, свободного места и аккуратного target; восстановление в рабочую БД аудит не выполнял.

<a id="s17"></a>
## 17. Тестирование

Найдено **24 test_* метода** в unittest test_backend/test_account/test_assistant; nested test_db — dependency helper, не отдельный test case. Последний исторический запуск в разговоре дал 24 успеха. **В этом аудите не перезапускались**, процент coverage неизвестен.

| Файл | Что проверяет | Что не доказывает |
|---|---|---|
| test_backend.py | API+PostgreSQL, auth/permissions, CRUD, обмены/конкурентность, files, AI tools, account/chat/reviews/reports | Schema создаётся metadata.create_all, это не проверка всей цепочки migrations |
| test_assistant.py | HTTPX mocks, key/model/provider errors, limits/timeouts | Реальную доступность модели |
| test_account.py | Temporary outbox, SMTP/TLS mock, sanitized warning, cooldown | Фактическую почтовую доставку |
| check_full_frontend.py | MockAPI screens/languages/themes/mobile/forms/uploads/trades/admin/AI/chat/reviews/account | Сквозной реальный frontend+backend+providers |
| check_reports_frontend.py | Изолированные globals/API, submit/decision/reply, parsing workspace | Полную интеграцию навигации SPA |

BackendTests создаёт уникальную schema `tradeloop_test_<uuid>`, Engine/search_path и metadata.create_all. На test — внешняя транзакция и savepoints, dependency override get_db, временный media. Public_snapshot хеширует реальные public rows/sequences до/после; cleanup удаляет только regex-проверенную test-schema. Тесты спроектированы сохранять public, но выполняют DDL и требуют CREATE SCHEMA, поэтому сейчас не запускались. Concurrency использует ThreadPoolExecutor/Barrier/отдельные Session; SMTP/Groq замоканы без расходов и рассылки.

```powershell
python -B -m unittest discover -s tests -v
# С работающим локальным сервером и Google Chrome:
python -B tests/check_frontend.py --url http://127.0.0.1:8000
python -B tests/check_frontend.py --url http://127.0.0.1:8000 --interactions-only
python -B tests/check_reports_frontend.py
```

Полная матрица — 27 представлений × 3 языка × 2 темы = 162 renders; interactions-only пропускает её, но проверяет workflows. --screenshots создаёт картинки, обычно не нужен. Playwright channel=chrome требует установленный Chrome, одного Python-пакета недостаточно.

Добавить: clean/install upgrade smoke, upgrade с предыдущей ревизии, настоящий UI↔API на отдельной БД, SMTP sandbox, EXIF/orientation, disk/DB failure, real expired JWT UX, reports account-switch/drafts, deletion listing+report, visibility paused/blocked, polling/SmartSwap load и saturation долгих AI-запросов. CI и coverage отчётов нет.

<a id="s18"></a>
## 18. Качество кода и результаты аудита

Это статические выводы, а не отчёт об эксплуатации уязвимостей. P0 ниже означает требование перед публичным production, не утверждение о произошедшем взломе. Примеры улучшений концептуальные и **не применены**. Ссылки привязаны к функциям и строкам текущего среза.

| ID / критичность | Место | Проблема, причина и последствия | Рекомендуемое решение |
|---|---|---|---|
| A01 / P1 | [app/routers/auth.py:44 (`login`)](app/routers/auth.py#L44), [app/routers/auth.py:15 (`register`)](app/routers/auth.py#L15) | Нет rate limit на вход/регистрацию. Argon2 дорогой, поэтому поток попыток расходует ресурсы; отсутствующий username проходит иной путь проверки | Shared limiter по IP/account, проверенная proxy policy, dummy hash и anti-abuse |
| A02 / P1 | [app/routers/listings.py:337 (`get_listing`)](app/routers/listings.py#L337), [app/services/matching.py:35 (`find_matches`)](app/services/matching.py#L35) | Detail по ID не ограничивает status/active owner; фильтры разных каталогов неодинаковы. Заблокированные/paused вещи могут оставаться видимыми некоторыми путями | Согласовать смысл публичности и централизовать query-policy с явными owner/admin исключениями |
| A03 / P1 | [app/services/trading.py:66 (`process_trade`)](app/services/trading.py#L66) | Cancel только pending; нет accepted cancellation/dispute/expiry. Резерв обеих вещей может зависнуть | Определить правила отмены/спора, затем атомарно освобождать reserved под locks и уведомлять участников |
| A04 / P1 | [app/routers/account.py:19 (`forgot_password`)](app/routers/account.py#L19), [app/services/account_email.py:59 (`deliver_account_email`)](app/services/account_email.py#L59) | Token commit до in-process callback; crash/SMTP error теряет письмо без retry | Transactional outbox + независимый worker, idempotency/backoff и защищённое хранение email payload |
| A05 / P1 | [app/routers/listings.py:381 (`upload_listing_images`)](app/routers/listings.py#L381), [app/services/uploads.py:13 (`save_image`)](app/services/uploads.py#L13) | Sync SQL/Pillow/disk внутри async endpoint может блокировать loop; lock держится во время обработки файлов | Вынести sync работу в ограниченный threadpool/worker, сократить DB-транзакцию, не делить Session между потоками |
| A06 / P1 при нескольких workers | [app/services/assistant.py:33 (`chat_slot`)](app/services/assistant.py#L33), [app/services/account_tokens.py:21 (`limit_account_action`)](app/services/account_tokens.py#L21) | Lock защищает один процесс; рестарт сбрасывает лимиты, workers умножают общий бюджет | Атомарный shared limiter с TTL, заранее выбранный fail-open/closed для разных операций |
| A07 / P1–P2 | [app/services/assistant.py:199 (`answer_question`)](app/services/assistant.py#L199) | Sync LLM ожидание занимает поток, request Session может держать connection/transaction; deadline не прерывает текущий вызов | Короткие DB sessions вокруг tools, изоляция интеграции, bounded concurrency, метрики, reuse HTTP client |
| A08 / P2 | [app/services/matching.py:35 (`find_matches`)](app/services/matching.py#L35), [app/static/workspace.js:344 (`tradesView`)](app/static/workspace.js#L344) | Все кандидаты в Python, сортировка до limit; UI делает per-row запросы вещей — сетевой N+1 | SQL prefilter, измеряемый bounded ranking, batch TradeSummary и eager loading |
| A09 / P2 | [app/static/workspace.js:303 (`submitListing`)](app/static/workspace.js#L303), [app/static/workspace.js:195 (`getListing`)](app/static/workspace.js#L195) | Несколько commits редактора дают partial save; Map без TTL устаревает при чужих изменениях | Агрегированный update DTO/транзакция для метаданных, отдельный media pipeline, версии/ETag/инвалидация |
| A10 / P2 | [app/routers/reports.py:16 (`create_report`)](app/routers/reports.py#L16), [app/routers/reviews.py:16 (`create_review`)](app/routers/reviews.py#L16), app/static/reports.js | Плотные строки с несколькими командами, длинные HTML-шаблоны, helper импортируется из другого router | Форматирование, typed services, общий trade_access service, ограниченные renderer-функции |
| A11 / P2 | [app/routers/reviews.py:16 (`create_review`)](app/routers/reviews.py#L16), [app/routers/listings.py:54 (`save_listing`)](app/routers/listings.py#L54), [app/routers/reports.py:16 (`create_report`)](app/routers/reports.py#L16) | Разный стиль rollback; broad IntegrityError иногда называется дубликатом независимо от constraint | Единая transaction boundary, mapping известных SQLSTATE/constraints и error envelope |
| A12 / P1 | [app/core/config.py:7 (`Settings`)](app/core/config.py#L7), [app/routers/users.py:25 (`update_my_profile`)](app/routers/users.py#L25), [app/core/security.py:20 (`create_access_token`)](app/core/security.py#L20) | DB_PASSWORD/SECRET_KEY обычные str; logout не отзывает JWT; email меняется без re-auth; sessionStorage доступен XSS | SecretStr с корректировкой consumers, redaction, sensitive re-auth, CSP и продуманная session policy |
| A13 / P0 перед production | app/main.py и инвентаризация checkout | Нет готовых TLS/deploy/health/backup/restore configs. Риск потери доступности/данных без восстановления | Staging, managed process, least privilege, DB+media backups, restore drill, alerts |
| A14 / P2 | app/static/reports.js; tests/check_reports_frontend.py | Нет полноценного draft/account-generation lifecycle как у chat/reviews; тест с подставными globals не проверяет реальную навигацию | Account/route guard после await, сохранение черновика, интеграционный UI-тест с оболочкой |
| A15 / P2 | requirements.txt; [tests/test_backend.py:65 (`setUpClass`)](tests/test_backend.py#L65) | Runtime/dev смешаны; transitive версии не locked; create_all не доказывает миграции; CI отсутствует | Группы зависимостей/lock, CI с PostgreSQL, clean upgrade tests, постепенно ruff/mypy |

Ни таблица, ни отсутствие dependency scanner не доказывают конкретную CVE. История Git/конфигурация облака/публичный сервер недоступны для такого вывода. Импорт между routers найден, но наличие циклического импорта с runtime-сбоем не подтверждено.

### Примеры улучшенного кода

Примеры объясняют направление и требуют тестов/адаптации. Они не должны копироваться как законченные функции без зависимостей.

**A01/A06 — общий лимит и одинаковая работа проверки пароля:**

```python
limiter.check(scope="login", ip=trusted_client_ip, account=username.casefold())
valid = verify_password(password, user.password_hash if user else DUMMY_HASH)
if user is None or not valid:
    raise invalid_credentials
# limiter здесь — предлагаемый shared компонент, не существующая переменная проекта.
```

**A02 — явная публичная query-policy:**

```python
public_query = select(Listing).join(User, Listing.owner_id == User.id).where(
    Listing.status == "available", User.is_active.is_(True)
)
# Право владельца/админа смотреть другое состояние задаётся отдельной веткой.
```

**A03/A09/A11 — транзакционная команда вместо частичных commits:**

```python
with session.begin():
    trade = lock_trade(session, trade_id)
    items = lock_trade_items_in_id_order(session, trade)
    validate_release_policy(trade, actor)
    release_reservations(items)
# Сначала нужна согласованная бизнес-политика отмены accepted.
```

**A04 — гарантируемая постановка работы на отправку:**

```python
with session.begin():
    issue_token_without_commit(session, user)
    enqueue_encrypted_email_outbox(session, email_payload)
# Worker отдельно читает задания, повторяет доставку и учитывает idempotency.
```

**A05/A07 — разделение блокирующей работы и ресурсов:**

```python
clean_bytes = await run_in_threadpool(decode_validate_encode, content)
# Для DB-части в другом потоке нужна собственная Session.
with SessionLocal() as db:
    context = read_minimal_context(db)
answer = provider.complete(context)  # Не держим DB-транзакцию ради HTTP-ожидания.
```

**A08 — заранее загрузить вещи списка обменов:**

```python
query = select(Trade).options(
    selectinload(Trade.offered_listing).selectinload(Listing.images),
    selectinload(Trade.requested_listing).selectinload(Listing.images),
)
# Нужен новый response DTO с краткими вещами, иначе UI не получит этот выигрыш.
```

**A10 — извлечь политику из HTTP-router:**

```python
# Предлагаемый services/trade_access.py:
def require_trade_participant(db: Session, trade_id: int, actor: User) -> Trade:
    ...
# messages/reviews импортируют сервис, не друг друга.
```

**A12 — скрывать представление секрета, не ломая потребителей:**

```python
class Settings(BaseSettings):
    SECRET_KEY: SecretStr

# jwt.encode/decode требуют settings.SECRET_KEY.get_secret_value().
```

**A13 — минимальная readiness, ещё не существующая в приложении:**

```python
@app.get("/health/ready")
def ready(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}
# Ошибка не должна раскрывать credentials/SQL; Groq не обязателен для каталога.
```

**A14 — не обновлять UI другого аккаунта запоздавшим ответом:**

```javascript
const generation = currentAccountGeneration;
const result = await api(url, options);
if (generation !== currentAccountGeneration || !form.isConnected) return;
```

**A15 — тестировать миграции отдельно от metadata:** на выделенной чистой тестовой БД выполнять `alembic upgrade head`, сверять ожидаемые таблицы/constraints и только потом запускать integration suite. Не использовать рабочую БД для destructive migration tests.

### SOLID, DRY, KISS, YAGNI

Монолит соответствует KISS/YAGNI: микросервисы пока добавят эксплуатационные расходы без доказанной пользы. DTO и отдельные services дают основу разделения ответственности. Но routers совмещают HTTP/SQL/domain; filters повторяются; wildcard imports затрудняют понимание зависимостей; workspace.js содержит много страниц/обработчиков. Следует рефакторить постепенно с сохранением API и тестами, а не переписывать всё на новый framework. Совпадение нескольких условий не означает, что универсальная «фабрика всего» улучшит читаемость.

<a id="s19"></a>
## 19. Масштабирование

Нагрузочных результатов нет. Следующие ограничения — выводы из структуры, не обещание конкретного числа пользователей.

| Компонент | Возможное узкое место | Направление и компромисс |
|---|---|---|
| App process | CPU/threadpool, sync внешние запросы | Вертикальные ресурсы, затем workers с shared limits |
| PostgreSQL primary | Connections, substring search/COUNT, contention | Pool budget, EXPLAIN/индексы, при необходимости PgBouncer |
| SmartSwap | Все кандидаты в памяти и Python sort | SQL prefilter/top-K, измерять качество подбора |
| Chat | Polling на каждый видимый диалог | Cursor/delta/backoff; позже WebSocket + fanout |
| Media | Один диск, I/O, большие оригиналы | Persistent shared storage, thumbnails, S3/CDN |
| SMTP | In-process callback и внешний отказ | Transactional outbox/worker/telemetry |
| Groq | Квота, latency, бюджет | Изоляция ресурсов, timeout/budget, graceful degradation |
| Process maps | Различаются между workers/restart | Shared limiter/cache, явная fail-policy |
| Backup | Не подтверждён restore | Совместный DB+media backup и регулярная проверка восстановления |

При N открытых видимых чатах расписание даёт примерно N/3 GET сообщений в секунду плюс N/10 unread; это формула polling, **не измеренная мощность сервера**. Дополнительно существуют send/read/history запросы.

Горизонтальное масштабирование требует общих JWT keys, storage/limits и единственного migration release job. Sticky sessions не решат потерю файлов на другом узле. WebSocket на нескольких workers потребует межпроцессной доставки и reconnect/recovery; сейчас её нет. Read replicas добавят lag: сразу после accept/confirm нельзя бездумно читать устаревшую реплику. Partitioning, Redis Cluster и Kafka преждевременны без реального объёма/метрик.

SPOF: PostgreSQL primary, media-диск, один app host/process. Groq/SMTP — внешние точки отказа отдельных функций. Groq error не должен отключать каталог; SMTP error влияет на recovery. Event-driven архитектура не реализована: DB notifications пишутся синхронно вместе с trade. Очередь прежде всего нужна долгим повторяемым side effects, не замене простых SELECT.

<a id="s20"></a>
## 20. Приоритетный план улучшений

Сложность относительная, сроки не выдумываются. P0 — критерий допуска к публичному production, не запрет локальной разработки.

| Приоритет | Изменение / польза | Сложность / необходимые изменения | Зависимости и риск |
|---|---|---|---|
| P0 | Backup+restore DB/media | Средняя: storage, retention, encryption, restore-окружение | Нужны RPO/RTO; неверный target восстановления опасен |
| P0 | TLS/deploy/secrets/private DB | Средняя: managed process, права, staging, proxy | Сервер/домен/оператор; доверие произвольным headers опасно |
| P1 | Anti-abuse/shared limiter | Средняя: общий auth/account/AI механизм | Fail policy, NAT/shared IP, ложные блокировки |
| P1 | Accepted cancellation/dispute | Высокая: новые состояния/права/резервы/уведомления | Сначала правила, иначе можно освободить переданную вещь |
| P1 | Единая visibility policy | Средняя: catalog/detail/AI/matching queries | Уточнить публичность paused/traded/blocked |
| P1 | Email outbox/worker | Средняя: jobs, protected payload, retry | Мониторинг/очередь, риск дублей и утечки action token |
| P1 | Изолировать upload/AI slow paths | Средняя: thread/session lifecycle, bounded queues | Не делить Session между потоками, учитывать память фото |
| P1 | Re-auth чувствительных действий | Средняя: текущий пароль/подтверждение/session policy | UX и восстановление доступа при смене email |
| P2 | Typed services, единые errors/log IDs | Средняя: refactor routers/reports/reviews | Сохранить контракты/permissions тестами |
| P2 | Batch trades/SQL matching/индексы | Средняя: DTO, eager loading, EXPLAIN | Качество ranking, реальные данные |
| P2 | CI/lock/migration tests | Средняя: отдельная DB, runtime/dev groups | Secrets CI и безопасная очистка |
| P2 | Media reconciliation/thumbnails | Средняя: jobs, storage lifecycle | Не удалять нужные файлы из-за ошибочной сверки |
| P2 | UI lifecycle/E2E | Средняя: настоящая оболочка и test API | Не создавать записи реальным пользователям |
| P2 | Метрики/health/structured logs | Средняя: redaction/exporters/dashboards | Не логировать JWT/письма/ключи |
| P3 | WebSocket/attachments/typing | Высокая: connect auth/fanout/reconnect | Private media policy, ограничения payload |
| P3 | Wishlist/saved search/counteroffers | Средняя–высокая: схемы и versioned terms | Согласованность резервов/условий |
| P3 | AI drafts/translation | Средняя: DTO и human review | Модель может выдумать характеристики |
| P3 | Semantic search/embeddings | Высокая: corpus/index/update/delete/evaluation | Внедрять при доказанной пользе, не из-за модного названия |

Сначала надёжность имеющихся сценариев, затем новая предметная функциональность, после этого масштабирование по измерениям. Микросервисы/Kubernetes/Redis Cluster/ML TrustScore не являются обязательным следующим шагом.

<a id="s21"></a>
## 21. Технический словарь

Словарь ниже объясняет понятия простыми словами, затем технически и на примере проекта. Термины отсутствующих технологий также помечены, чтобы не спутать план и реализацию.

| Термин | Простыми словами | Профессионально и пример TradeLoop |
|---|---|---|
| Backend / Frontend | Сервер / браузерная часть | FastAPI+PostgreSQL / HTML CSS JS SPA |
| API / endpoint | Договор программ / конкретная операция | HTTP contract, POST /trades/id/messages |
| REST | Работа с ресурсами через HTTP | GET/POST/PATCH/DELETE; action paths делают API практическим, не строго REST |
| ASGI / Uvicorn | Интерфейс приложения / HTTP-сервер | Uvicorn вызывает app.main:app по ASGI |
| Router | Группа адресов | APIRouter в routers/trades.py |
| Middleware | Прослойка вокруг запроса | Можно добавить CORS/logging; специальных таких policies сейчас нет |
| DI / Depends | Получить нужную зависимость автоматически | get_db и get_current_user в handler |
| Service Layer | Слой правил, общих для HTTP-обработчиков | process_trade и find_matches |
| DTO / Schema | Форма передаваемых данных / её правила | ReviewCreate с rating 1–5 |
| Validation / Serialization | Проверить вход / создать JSON выхода | Field и UserResponse без password_hash |
| ORM / DBAPI | Объекты поверх SQL / драйвер | SQLAlchemy Session поверх psycopg |
| Engine / Pool | Доступ к БД / переиспользование подключений | create_engine, pool_pre_ping |
| Session | Контекст ORM-работы | Отслеживание изменений до commit |
| Transaction / ACID | Изменения целиком либо отмена / свойства надёжности | Резервирование двух вещей одним commit |
| Commit / Rollback / Flush | Подтвердить / отменить / отправить SQL без commit | Trade получает ID перед Notification через flush |
| Row lock | Занять строку для изменения | SELECT FOR UPDATE при accept |
| Race condition / Deadlock | Конкурирующие действия / взаимное ожидание | Два accept одной вещи; order by ID снижает lock-cycle риск |
| PK / FK | ID строки / ссылка | listings.id / owner_id→users.id |
| UNIQUE / CHECK | Запрет дубля / допустимые значения | trade+author у reviews; rating BETWEEN 1 AND 5 |
| NULL / Default | Отсутствие / значение по умолчанию | read_at null; ORM default не равен server_default |
| Index | Структура ускорения поиска | trade_messages(trade_id,id) |
| Enum / Literal | Набор допустимых вариантов | TradeStatus в Python; SQL string+CHECK |
| One-to-one | Одна вещь — одна деталь | listing↔vehicle_details с shared PK |
| One-to-many | Одна вещь — много записей | listing_images |
| Many-to-many | Много пользователей — много вещей | favorites как связующая таблица |
| Cascade / SET NULL | Удалить детей / оставить без ссылки | Фото удаляются, report сохраняет snapshot |
| Delete-orphan | Удалить объект, убранный из ORM-коллекции | preferences relationship |
| Migration / Revision / Head | Версия структуры / её ID / последняя | Alembic 55409bfb527f |
| Autogenerate | Подготовить разницу схемы и metadata | Alembic revision требует review перед upgrade |
| N+1 | Много мелких запросов | tradeItems в цикле списка обменов |
| Eager / Lazy loading | Заранее / по обращению загрузить связь | selectinload images против ленивого owner |
| Pagination / Cursor | Список частями / указатель | limit/offset и before_id/after_id |
| Idempotency | Повтор не создаёт новый результат | client_id chat message |
| Authentication / Authorization | Кто это / можно ли ему действие | JWT / owner-participant-role checks |
| RBAC / IDOR | Права по ролям / доступ по подменённому ID | require_admin / защита чужого chat |
| JWT / Bearer | Подписанный пропуск / способ предъявления | sub/exp/ver; Authorization header |
| Access / Refresh | Короткий пропуск / обновление пропуска | Access есть, refresh отсутствует |
| OAuth2 | Делегированная авторизация | Login form имеет такое имя, внешний OAuth flow не реализован |
| Hash / Argon2 | Отпечаток / дорогой password hash | SHA-256 случайной ссылки; pwdlib для пароля |
| SecretStr | Тип, скрывающий repr | SMTP_PASSWORD; не шифрование .env |
| TTL / Expiry | Срок жизни | reset expires_at; Redis TTL отсутствует |
| Rate limit | Ограничение частоты | 8 AI requests/минуту/user/process |
| XSS / SQL injection | Чужой JS / ввод как SQL-код | h/textContent / параметризованный SQLAlchemy |
| CSRF / CORS / CSP | Подделанный запрос / чтение cross-origin / политика ресурсов | Bearer same-origin; специальных middleware policies нет |
| TLS / HTTPS / STARTTLS | Шифрованный канал / HTTP поверх TLS / переход SMTP на TLS | Groq HTTPS; SMTP port 587/starttls |
| SMTP / Outbox | Доставка писем / исходящие задания | smtplib и private .eml; DB transactional outbox пока нет |
| BackgroundTasks | Callback после ответа | Email в том же приложении, не durable queue |
| Worker / Broker / Result backend | Исполнитель / очередь / результаты | Celery-контур отсутствует; Uvicorn process — другой смысл worker |
| Async/await / Event loop | Ожидание без остановки других задач / диспетчер | UploadFile.read и browser fetch; Pillow всё ещё sync |
| Threadpool / Parallelism | Потоки для работы / одновременное выполнение | Sync handlers в потоках; процессы могут исполняться параллельно |
| Concurrency | Несколько действий в работе | Ожидающие SQL/HTTP, не обязательно одновременный CPU |
| Polling / WebSocket | Периодически спросить / постоянный канал | Чат использует polling, WebSocket не реализован |
| SPA / DOM / Routing | Один HTML / дерево элементов / выбор экрана | Hash routes и workspace.js |
| State / Cache invalidation | Текущее состояние / удалить устаревшее | S.user, S.cache.delete |
| sessionStorage / localStorage | Память вкладки / origin-хранилище | JWT / тема и язык |
| IIFE / Closure | Модуль-функция / закрытая память | assistant.js/chat.js |
| AbortController | Отменить ожидание fetch | AI timeout и account switch |
| JSON / Multipart | Структуры / тело с файлами | DTO responses / UploadFile |
| OpenAPI / Swagger | Спецификация / UI документации | /openapi.json и /docs |
| Fixture / Mock | Данные проверки / подставной компонент | Test schema users / SMTP и HTTPX mocks |
| Unit / Integration / E2E | Проверка функции / компонентов / всей цепочки | Provider unit и PostgreSQL integration; browser API mocked |
| Coverage | Доля исполненного кода | Не измерена, число тестов не равно проценту |
| LLM / Prompt | Языковая модель / инструкция и контекст | Groq completion и system policy |
| Tool calling / Allowlist | Просьба модели выполнить функцию / список разрешённых | search_listings, только проверенный Python dispatch |
| Prompt injection | Вредные инструкции в данных | Описание listing не должно менять system policy |
| RAG / Embedding / Vector DB | Поиск контекста / числовое представление / векторное хранилище | Такой pipeline отсутствует, есть SQL tools |
| MCP Host/Client/Server | Среда ИИ / соединитель / поставщик capabilities | В TradeLoop не подключены |
| MCP Tools/Resources/Prompts/Transport | Действия / данные / шаблоны / канал протокола | Не путать с локальными tools Groq без MCP |
| Reverse proxy / CDN | Внешний сервер / доставка копий ближе к клиенту | Предлагаемый TLS proxy и будущие фото; configs нет |
| CI/CD / Lock file | Автоматизация выпуска / точные версии графа | CI отсутствует, requirements pins не полный lock |
| Backup / Restore | Сохранить / восстановить | Нужны PostgreSQL и media вместе |
| SLA / RPO / RTO | Цели доступности / допустимая потеря / время восстановления | Для TradeLoop не определены |
| SPOF / Observability | Одна точка отказа / понимание состояния по сигналам | Один media-диск; logs частичные, metrics/traces не подключены |

<a id="s22"></a>
## 22. Итоговая техническая оценка

Оценка экспертная, не сертификат и не load-test. 1 — нет основы; 5 — рабочая локальная система с серьёзными пробелами; 8 — зрелость с эксплуатационными доказательствами; 10 требует значительно более строгих подтверждений, чем доступны здесь.

| Направление | /10 | Основание |
|---|---:|---|
| Архитектура | 7 | Понятный монолит/DTO/services; SQL/domain в routers, глобальные JS-связи |
| Качество кода | 6 | Хорошие типы/locks; плотный reports-код, imports *, дублирование |
| База данных | 7 | FK/UNIQUE/CHECK/migrations/transactions; часть инвариантов только API |
| Безопасность | 6 | Argon2/JWT ver/object access/token hashes; anti-abuse и hardening неполны |
| Производительность | 5 | Eager/pagination есть; full matching/polling/sync upload, метрик нет |
| Масштабируемость | 4 | Process-local limits, локальные файлы, долгие внешние запросы |
| DevOps | 3 | Локальный запуск/Alembic есть; deploy/CI/health/restore не автоматизированы |
| Тестирование | 7 | Содержательные DB/API/concurrency/mock browser; нет coverage/migration/full E2E/load |
| Документация | 7 | После среза есть карта/контракты/схема, актуальность нужно поддерживать |
| Production readiness | 4 | Подходит локальной демонстрации, требует закрытия P0/P1 перед public |

Среднее субъективных баллов — **5,6/10**; это не измеренная характеристика сервиса. Число функций само по себе не повышает production readiness.

**Сильные стороны:** серверные object permissions, явные состояния/locks обмена, совместные резервы, Argon2 и token hashes, одноразовые ссылки, read-only AI allowlist, проверка фото, приватность чата, schema-driven API и реальные integration tests с контролем public snapshot.

**Слабые стороны:** зависший accepted trade, непоследовательная visibility, process-local budgets, негарантированная почта, смешанная sync/async нагрузка, локальный media, неполные E2E, отсутствие production pipeline/restore и неодинаковый стиль новых модулей.

### Контроль полноты

- [x] Все 22 направления раскрыты; отсутствующие технологии явно обозначены.
- [x] Есть архитектурные, sequence и flowchart схемы; полная ERD в DATABASE.md.
- [x] Все прикладные таблицы/колонки/ограничения и фактический каталог БД опубликованы отдельно от ORM.
- [x] Все операции OpenAPI, параметры и компонентные схемы включены в API.md.
- [x] Версии Python/PostgreSQL/пакетов подтверждены чтением окружения.
- [x] Реальные реализации handlers доступны в API-приложении; рекомендации не применялись.
- [x] Запуск, инфраструктурные ограничения, тесты, словарь, оценки и приоритеты включены.
- [x] Не заявлены вымышленные coverage/RPS/SLA и не опубликованы секреты.
- [ ] Повторные live SMTP/Groq, clean install migration, restore и load tests не выполнены: это явно отмеченные границы аудита.
