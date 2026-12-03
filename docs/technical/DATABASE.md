# Полная схема базы данных

[Главный документ](../../PROJECT_TECHNICAL_DOCUMENTATION_RU.md#s5)

Модель SQLAlchemy, миграции и фактическая схема представлены отдельно. Значения ORM default работают при вставке через ORM; server_default работает в PostgreSQL. «—» означает отсутствие декларации.

Фактическая версия PostgreSQL: **18.7**. Прочитан только каталог схемы в транзакции READ ONLY; содержимое пользовательских таблиц не выгружалось.

```mermaid
erDiagram
    users {
        INTEGER id PK
        VARCHAR_50_ username
        VARCHAR_255_ email
        VARCHAR_255_ password_hash
        VARCHAR_10_ role
        BOOLEAN is_active
        DATETIME created_at
        VARCHAR_500_ avatar_url
        BOOLEAN is_email_verified
        INTEGER token_version
        VARCHAR_64_ email_verification_token_hash
        DATETIME email_verification_expires_at
        VARCHAR_64_ password_reset_token_hash
        DATETIME password_reset_expires_at
    }
    categories {
        INTEGER id PK
        VARCHAR_100_ name
        VARCHAR_50_ slug
    }
    subcategories {
        INTEGER id PK
        INTEGER category_id FK
        VARCHAR_100_ name
    }
    categories ||--o{ subcategories : "category_id"
    listings {
        INTEGER id PK
        INTEGER owner_id FK
        INTEGER category_id FK
        INTEGER subcategory_id FK
        VARCHAR_150_ title
        TEXT description
        NUMERIC_14__2_ estimated_value
        VARCHAR_100_ city
        VARCHAR_50_ condition
        VARCHAR_20_ status
        DATETIME created_at
        BOOLEAN is_admin_paused
    }
    categories ||--o{ listings : "category_id"
    users ||--o{ listings : "owner_id"
    subcategories |o--o{ listings : "subcategory_id"
    listing_images {
        INTEGER id PK
        INTEGER listing_id FK
        VARCHAR_500_ image_url
    }
    listings ||--o{ listing_images : "listing_id"
    listing_preferences {
        INTEGER id PK
        INTEGER listing_id FK
        INTEGER category_id FK
        INTEGER subcategory_id FK
        VARCHAR_50_ condition
    }
    categories ||--o{ listing_preferences : "category_id"
    listings ||--o{ listing_preferences : "listing_id"
    subcategories |o--o{ listing_preferences : "subcategory_id"
    product_details {
        INTEGER listing_id PK
        VARCHAR_100_ brand
        VARCHAR_100_ model
    }
    listings ||--o| product_details : "listing_id"
    vehicle_details {
        INTEGER listing_id PK
        VARCHAR_100_ brand
        VARCHAR_100_ model
        INTEGER year
        INTEGER mileage
        VARCHAR_50_ color
        VARCHAR_50_ fuel_type
        VARCHAR_50_ transmission
        NUMERIC_5__2_ engine_volume
    }
    listings ||--o| vehicle_details : "listing_id"
    property_details {
        INTEGER listing_id PK
        NUMERIC_12__2_ area
        INTEGER rooms
        INTEGER bathrooms
        INTEGER floor
        INTEGER total_floors
        VARCHAR_100_ renovation
    }
    listings ||--o| property_details : "listing_id"
    trades {
        INTEGER id PK
        INTEGER sender_id FK
        INTEGER receiver_id FK
        INTEGER offered_listing_id FK
        INTEGER requested_listing_id FK
        TEXT comment
        VARCHAR_20_ status
        BOOLEAN sender_confirmed
        BOOLEAN receiver_confirmed
        DATETIME created_at
        DATETIME completed_at
    }
    listings ||--o{ trades : "offered_listing_id"
    users ||--o{ trades : "sender_id"
    listings ||--o{ trades : "requested_listing_id"
    users ||--o{ trades : "receiver_id"
    favorites {
        INTEGER id PK
        INTEGER user_id FK
        INTEGER listing_id FK
        DATETIME created_at
    }
    listings ||--o{ favorites : "listing_id"
    users ||--o{ favorites : "user_id"
    notifications {
        INTEGER id PK
        INTEGER user_id FK
        INTEGER trade_id FK
        VARCHAR_50_ event_type
        TEXT message
        BOOLEAN is_read
        DATETIME created_at
    }
    trades |o--o{ notifications : "trade_id"
    users ||--o{ notifications : "user_id"
    trade_messages {
        INTEGER id PK
        INTEGER trade_id FK
        INTEGER sender_id FK
        CHAR_32_ client_id
        TEXT body
        DATETIME created_at
        DATETIME read_at
    }
    users ||--o{ trade_messages : "sender_id"
    trades ||--o{ trade_messages : "trade_id"
    reviews {
        INTEGER id PK
        INTEGER trade_id FK
        INTEGER author_id FK
        INTEGER recipient_id FK
        INTEGER rating
        TEXT comment
        DATETIME created_at
    }
    users ||--o{ reviews : "recipient_id"
    users ||--o{ reviews : "author_id"
    trades ||--o{ reviews : "trade_id"
    reports {
        INTEGER id PK
        INTEGER listing_id FK
        INTEGER reporter_id FK
        VARCHAR_150_ listing_title
        TEXT reason
        VARCHAR_20_ status
        TEXT response
        INTEGER reviewed_by FK
        DATETIME created_at
        DATETIME reviewed_at
    }
    users ||--o{ reports : "reporter_id"
    users |o--o{ reports : "reviewed_by"
    listings |o--o{ reports : "listing_id"
```

## `users` — Аккаунты, доступ, подтверждение почты и восстановление пароля

Модель: [app/models/user.py:7](../../app/models/user.py#L7).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| username | VARCHAR(50) | нет |  | — | — | Публичное имя для входа |
| email | VARCHAR(255) | нет |  | — | — | Приватный адрес почты |
| password_hash | VARCHAR(255) | нет |  | — | — | Хеш Argon2; не исходный пароль |
| role | VARCHAR(10) | нет |  | user | — | Прикладная роль user/admin |
| is_active | BOOLEAN | нет |  | True | — | Разрешён ли доступ аккаунту |
| created_at | DATETIME | нет |  | — | now() | Момент создания |
| avatar_url | VARCHAR(500) | да |  | — | — | Путь к аватару |
| is_email_verified | BOOLEAN | нет |  | False | false | Факт подтверждения почты |
| token_version | INTEGER | нет |  | 0 | 0 | Версия сеансов: увеличение отзывает старые JWT |
| email_verification_token_hash | VARCHAR(64) | да |  | — | — | Хеш одноразового токена (SHA-256), не открытый токен |
| email_verification_expires_at | DATETIME | да |  | — | — | Срок действия одноразовой ссылки |
| password_reset_token_hash | VARCHAR(64) | да |  | — | — | Хеш одноразового токена (SHA-256), не открытый токен |
| password_reset_expires_at | DATETIME | да |  | — | — | Срок действия одноразовой ссылки |

**Ограничения ORM:**

- `UniqueConstraint`: `email`; имя `автоматическое`.
- `UniqueConstraint`: `username`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.

**Индексы ORM:** Только индексы PK/UNIQUE.

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".users_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "username",
      "type": "VARCHAR(50)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "email",
      "type": "VARCHAR(255)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "password_hash",
      "type": "VARCHAR(255)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "role",
      "type": "VARCHAR(10)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "is_active",
      "type": "BOOLEAN",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "created_at",
      "type": "TIMESTAMP",
      "nullable": false,
      "default": "now()",
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "avatar_url",
      "type": "VARCHAR(500)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "is_email_verified",
      "type": "BOOLEAN",
      "nullable": false,
      "default": "false",
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "token_version",
      "type": "INTEGER",
      "nullable": false,
      "default": "0",
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "email_verification_token_hash",
      "type": "VARCHAR(64)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "email_verification_expires_at",
      "type": "TIMESTAMP",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "password_reset_token_hash",
      "type": "VARCHAR(64)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "password_reset_expires_at",
      "type": "TIMESTAMP",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "users_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [],
  "unique": [
    {
      "column_names": [
        "email"
      ],
      "name": "users_email_key",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    },
    {
      "column_names": [
        "username"
      ],
      "name": "users_username_key",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    }
  ],
  "checks": [],
  "indexes": [
    {
      "name": "users_email_key",
      "unique": true,
      "column_names": [
        "email"
      ],
      "duplicates_constraint": "users_email_key",
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "users_username_key",
      "unique": true,
      "column_names": [
        "username"
      ],
      "duplicates_constraint": "users_username_key",
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `categories` — Три верхнеуровневых направления каталога

Модель: [app/models/category.py:6](../../app/models/category.py#L6).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| name | VARCHAR(100) | нет |  | — | — | Отображаемое название |
| slug | VARCHAR(50) | нет |  | — | — | Стабильный машинный код |

**Ограничения ORM:**

- `UniqueConstraint`: `slug`; имя `автоматическое`.
- `UniqueConstraint`: `name`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.

**Индексы ORM:** Только индексы PK/UNIQUE.

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".categories_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "name",
      "type": "VARCHAR(100)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "slug",
      "type": "VARCHAR(50)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "categories_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [],
  "unique": [
    {
      "column_names": [
        "name"
      ],
      "name": "categories_name_key",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    },
    {
      "column_names": [
        "slug"
      ],
      "name": "categories_slug_key",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    }
  ],
  "checks": [],
  "indexes": [
    {
      "name": "categories_name_key",
      "unique": true,
      "column_names": [
        "name"
      ],
      "duplicates_constraint": "categories_name_key",
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "categories_slug_key",
      "unique": true,
      "column_names": [
        "slug"
      ],
      "duplicates_constraint": "categories_slug_key",
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `subcategories` — Подкатегории внутри направления

Модель: [app/models/category.py:13](../../app/models/category.py#L13).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| category_id | INTEGER | нет | categories.id; ON DELETE NO ACTION | — | — | Направление каталога |
| name | VARCHAR(100) | нет |  | — | — | Отображаемое название |

**Ограничения ORM:**

- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.
- `UniqueConstraint`: `category_id, name`; имя `автоматическое`.
- `ForeignKeyConstraint`: `category_id`; имя `автоматическое`.

**Индексы ORM:** ix_subcategories_category_id (category_id), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".subcategories_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "category_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "name",
      "type": "VARCHAR(100)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "subcategories_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "subcategories_category_id_fkey",
      "constrained_columns": [
        "category_id"
      ],
      "referred_schema": "public",
      "referred_table": "categories",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    }
  ],
  "unique": [
    {
      "column_names": [
        "category_id",
        "name"
      ],
      "name": "subcategories_category_id_name_key",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    }
  ],
  "checks": [],
  "indexes": [
    {
      "name": "ix_subcategories_category_id",
      "unique": false,
      "column_names": [
        "category_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "subcategories_category_id_name_key",
      "unique": true,
      "column_names": [
        "category_id",
        "name"
      ],
      "duplicates_constraint": "subcategories_category_id_name_key",
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `listings` — Общие данные вещи и состояние публикации

Модель: [app/models/listing.py:17](../../app/models/listing.py#L17).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| owner_id | INTEGER | нет | users.id; ON DELETE NO ACTION | — | — | Владелец объявления |
| category_id | INTEGER | нет | categories.id; ON DELETE NO ACTION | — | — | Направление каталога |
| subcategory_id | INTEGER | да | subcategories.id; ON DELETE NO ACTION | — | — | Необязательная подкатегория |
| title | VARCHAR(150) | нет |  | — | — | Заголовок |
| description | TEXT | нет |  | — | — | Описание состояния и условий |
| estimated_value | NUMERIC(14, 2) | нет |  | — | — | Оценка владельца в USD, а не платёж |
| city | VARCHAR(100) | нет |  | — | — | Город |
| condition | VARCHAR(50) | да |  | — | — | Условие/состояние вещи |
| status | VARCHAR(20) | нет |  | available | — | Строковое состояние; допустимые значения в CHECK/схеме |
| created_at | DATETIME | нет |  | — | now() | Момент создания |
| is_admin_paused | BOOLEAN | нет |  | False | false | Признак административной приостановки |

**Ограничения ORM:**

- `ForeignKeyConstraint`: `owner_id`; имя `автоматическое`.
- `CheckConstraint`: `status IN ('available', 'reserved', 'paused', 'traded')`; имя `автоматическое`.
- `ForeignKeyConstraint`: `subcategory_id`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `category_id`; имя `автоматическое`.
- `CheckConstraint`: `estimated_value >= 0`; имя `автоматическое`.

**Индексы ORM:** ix_listings_status (status), unique=False; ix_listings_owner_id (owner_id), unique=False; ix_listings_subcategory_id (subcategory_id), unique=False; ix_listings_category_id (category_id), unique=False; ix_listings_city (city), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".listings_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "owner_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "category_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "subcategory_id",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "title",
      "type": "VARCHAR(150)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "description",
      "type": "TEXT",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "estimated_value",
      "type": "NUMERIC(14, 2)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "city",
      "type": "VARCHAR(100)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "condition",
      "type": "VARCHAR(50)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "status",
      "type": "VARCHAR(20)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "created_at",
      "type": "TIMESTAMP",
      "nullable": false,
      "default": "now()",
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "is_admin_paused",
      "type": "BOOLEAN",
      "nullable": false,
      "default": "false",
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "listings_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "listings_category_id_fkey",
      "constrained_columns": [
        "category_id"
      ],
      "referred_schema": "public",
      "referred_table": "categories",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "listings_owner_id_fkey",
      "constrained_columns": [
        "owner_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "listings_subcategory_id_fkey",
      "constrained_columns": [
        "subcategory_id"
      ],
      "referred_schema": "public",
      "referred_table": "subcategories",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    }
  ],
  "unique": [],
  "checks": [
    {
      "name": "listings_estimated_value_check",
      "sqltext": "estimated_value >= 0::numeric",
      "comment": null
    },
    {
      "name": "listings_status_check",
      "sqltext": "status::text = ANY (ARRAY['available'::character varying, 'reserved'::character varying, 'paused'::character varying, 'traded'::character varying]::text[])",
      "comment": null
    }
  ],
  "indexes": [
    {
      "name": "ix_listings_category_id",
      "unique": false,
      "column_names": [
        "category_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_listings_city",
      "unique": false,
      "column_names": [
        "city"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_listings_owner_id",
      "unique": false,
      "column_names": [
        "owner_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_listings_status",
      "unique": false,
      "column_names": [
        "status"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_listings_subcategory_id",
      "unique": false,
      "column_names": [
        "subcategory_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `listing_images` — Пути к фотографиям объявления

Модель: [app/models/listing.py:46](../../app/models/listing.py#L46).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| listing_id | INTEGER | нет | listings.id; ON DELETE CASCADE | — | — | Объявление; в details одновременно PK и FK |
| image_url | VARCHAR(500) | нет |  | — | — | Относительный публичный путь к файлу |

**Ограничения ORM:**

- `ForeignKeyConstraint`: `listing_id`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.

**Индексы ORM:** ix_listing_images_listing_id (listing_id), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".listing_images_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "listing_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "image_url",
      "type": "VARCHAR(500)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "listing_images_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "listing_images_listing_id_fkey",
      "constrained_columns": [
        "listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    }
  ],
  "unique": [],
  "checks": [],
  "indexes": [
    {
      "name": "ix_listing_images_listing_id",
      "unique": false,
      "column_names": [
        "listing_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `listing_preferences` — Предпочтения владельца для обмена

Модель: [app/models/listing.py:52](../../app/models/listing.py#L52).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| listing_id | INTEGER | нет | listings.id; ON DELETE CASCADE | — | — | Объявление; в details одновременно PK и FK |
| category_id | INTEGER | нет | categories.id; ON DELETE NO ACTION | — | — | Направление каталога |
| subcategory_id | INTEGER | да | subcategories.id; ON DELETE NO ACTION | — | — | Необязательная подкатегория |
| condition | VARCHAR(50) | да |  | — | — | Условие/состояние вещи |

**Ограничения ORM:**

- `ForeignKeyConstraint`: `subcategory_id`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `listing_id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `category_id`; имя `автоматическое`.

**Индексы ORM:** ix_listing_preferences_listing_id (listing_id), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".listing_preferences_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "listing_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "category_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "subcategory_id",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "condition",
      "type": "VARCHAR(50)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "listing_preferences_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "listing_preferences_category_id_fkey",
      "constrained_columns": [
        "category_id"
      ],
      "referred_schema": "public",
      "referred_table": "categories",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "listing_preferences_listing_id_fkey",
      "constrained_columns": [
        "listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    },
    {
      "name": "listing_preferences_subcategory_id_fkey",
      "constrained_columns": [
        "subcategory_id"
      ],
      "referred_schema": "public",
      "referred_table": "subcategories",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    }
  ],
  "unique": [],
  "checks": [],
  "indexes": [
    {
      "name": "ix_listing_preferences_listing_id",
      "unique": false,
      "column_names": [
        "listing_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `product_details` — Дополнительные свойства товара

Модель: [app/models/product.py:6](../../app/models/product.py#L6).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| listing_id | INTEGER | нет | PK listings.id; ON DELETE CASCADE | — | — | Объявление; в details одновременно PK и FK |
| brand | VARCHAR(100) | да |  | — | — | Марка |
| model | VARCHAR(100) | да |  | — | — | Модель |

**Ограничения ORM:**

- `ForeignKeyConstraint`: `listing_id`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `listing_id`; имя `автоматическое`.

**Индексы ORM:** Только индексы PK/UNIQUE.

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "listing_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "brand",
      "type": "VARCHAR(100)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "model",
      "type": "VARCHAR(100)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "listing_id"
    ],
    "name": "product_details_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "product_details_listing_id_fkey",
      "constrained_columns": [
        "listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    }
  ],
  "unique": [],
  "checks": [],
  "indexes": []
}
```
</details>

## `vehicle_details` — Характеристики транспорта

Модель: [app/models/vehicle.py:7](../../app/models/vehicle.py#L7).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| listing_id | INTEGER | нет | PK listings.id; ON DELETE CASCADE | — | — | Объявление; в details одновременно PK и FK |
| brand | VARCHAR(100) | да |  | — | — | Марка |
| model | VARCHAR(100) | да |  | — | — | Модель |
| year | INTEGER | да |  | — | — | Год выпуска |
| mileage | INTEGER | да |  | — | — | Пробег |
| color | VARCHAR(50) | да |  | — | — | Цвет |
| fuel_type | VARCHAR(50) | да |  | — | — | Тип топлива |
| transmission | VARCHAR(50) | да |  | — | — | Коробка передач |
| engine_volume | NUMERIC(5, 2) | да |  | — | — | Объём двигателя |

**Ограничения ORM:**

- `ForeignKeyConstraint`: `listing_id`; имя `автоматическое`.
- `CheckConstraint`: `engine_volume IS NULL OR engine_volume > 0`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `listing_id`; имя `автоматическое`.
- `CheckConstraint`: `mileage IS NULL OR mileage >= 0`; имя `автоматическое`.
- `CheckConstraint`: `year IS NULL OR year >= 1800`; имя `автоматическое`.

**Индексы ORM:** Только индексы PK/UNIQUE.

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "listing_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "brand",
      "type": "VARCHAR(100)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "model",
      "type": "VARCHAR(100)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "year",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "mileage",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "color",
      "type": "VARCHAR(50)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "fuel_type",
      "type": "VARCHAR(50)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "transmission",
      "type": "VARCHAR(50)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "engine_volume",
      "type": "NUMERIC(5, 2)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "listing_id"
    ],
    "name": "vehicle_details_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "vehicle_details_listing_id_fkey",
      "constrained_columns": [
        "listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    }
  ],
  "unique": [],
  "checks": [
    {
      "name": "vehicle_details_engine_volume_check",
      "sqltext": "engine_volume IS NULL OR engine_volume > 0::numeric",
      "comment": null
    },
    {
      "name": "vehicle_details_mileage_check",
      "sqltext": "mileage IS NULL OR mileage >= 0",
      "comment": null
    },
    {
      "name": "vehicle_details_year_check",
      "sqltext": "year IS NULL OR year >= 1800",
      "comment": null
    }
  ],
  "indexes": []
}
```
</details>

## `property_details` — Характеристики недвижимости

Модель: [app/models/property.py:7](../../app/models/property.py#L7).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| listing_id | INTEGER | нет | PK listings.id; ON DELETE CASCADE | — | — | Объявление; в details одновременно PK и FK |
| area | NUMERIC(12, 2) | нет |  | — | — | Площадь |
| rooms | INTEGER | да |  | — | — | Число комнат |
| bathrooms | INTEGER | да |  | — | — | Число санузлов |
| floor | INTEGER | да |  | — | — | Этаж |
| total_floors | INTEGER | да |  | — | — | Этажность |
| renovation | VARCHAR(100) | да |  | — | — | Ремонт |

**Ограничения ORM:**

- `CheckConstraint`: `rooms IS NULL OR rooms >= 0`; имя `автоматическое`.
- `CheckConstraint`: `total_floors IS NULL OR total_floors > 0`; имя `автоматическое`.
- `CheckConstraint`: `area > 0`; имя `автоматическое`.
- `CheckConstraint`: `bathrooms IS NULL OR bathrooms >= 0`; имя `автоматическое`.
- `ForeignKeyConstraint`: `listing_id`; имя `автоматическое`.
- `CheckConstraint`: `floor IS NULL OR total_floors IS NULL OR floor <= total_floors`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `listing_id`; имя `автоматическое`.

**Индексы ORM:** Только индексы PK/UNIQUE.

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "listing_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "area",
      "type": "NUMERIC(12, 2)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "rooms",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "bathrooms",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "floor",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "total_floors",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "renovation",
      "type": "VARCHAR(100)",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "listing_id"
    ],
    "name": "property_details_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "property_details_listing_id_fkey",
      "constrained_columns": [
        "listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    }
  ],
  "unique": [],
  "checks": [
    {
      "name": "property_details_area_check",
      "sqltext": "area > 0::numeric",
      "comment": null
    },
    {
      "name": "property_details_bathrooms_check",
      "sqltext": "bathrooms IS NULL OR bathrooms >= 0",
      "comment": null
    },
    {
      "name": "property_details_check",
      "sqltext": "floor IS NULL OR total_floors IS NULL OR floor <= total_floors",
      "comment": null
    },
    {
      "name": "property_details_rooms_check",
      "sqltext": "rooms IS NULL OR rooms >= 0",
      "comment": null
    },
    {
      "name": "property_details_total_floors_check",
      "sqltext": "total_floors IS NULL OR total_floors > 0",
      "comment": null
    }
  ],
  "indexes": []
}
```
</details>

## `trades` — Предложения и двустороннее завершение обмена

Модель: [app/models/trade.py:15](../../app/models/trade.py#L15).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| sender_id | INTEGER | нет | users.id; ON DELETE NO ACTION | — | — | Автор предложения или сообщения |
| receiver_id | INTEGER | нет | users.id; ON DELETE NO ACTION | — | — | Получатель предложения |
| offered_listing_id | INTEGER | нет | listings.id; ON DELETE NO ACTION | — | — | Предлагаемая вещь |
| requested_listing_id | INTEGER | нет | listings.id; ON DELETE NO ACTION | — | — | Запрашиваемая вещь |
| comment | TEXT | да |  | — | — | Необязательный текст отзыва/предложения |
| status | VARCHAR(20) | нет |  | pending | — | Строковое состояние; допустимые значения в CHECK/схеме |
| sender_confirmed | BOOLEAN | нет |  | False | — | Подтверждение отправителя |
| receiver_confirmed | BOOLEAN | нет |  | False | — | Подтверждение получателя |
| created_at | DATETIME | нет |  | — | now() | Момент создания |
| completed_at | DATETIME | да |  | — | — | Время окончательного завершения |

**Ограничения ORM:**

- `CheckConstraint`: `offered_listing_id != requested_listing_id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `sender_id`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `requested_listing_id`; имя `автоматическое`.
- `CheckConstraint`: `sender_id != receiver_id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `offered_listing_id`; имя `автоматическое`.
- `CheckConstraint`: `status IN ('pending', 'accepted', 'rejected', 'cancelled', 'completed')`; имя `автоматическое`.
- `ForeignKeyConstraint`: `receiver_id`; имя `автоматическое`.

**Индексы ORM:** ix_trades_requested_listing_id (requested_listing_id), unique=False; ix_trades_offered_listing_id (offered_listing_id), unique=False; ix_trades_sender_id (sender_id), unique=False; ix_trades_receiver_id (receiver_id), unique=False; ix_trades_status (status), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".trades_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "sender_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "receiver_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "offered_listing_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "requested_listing_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "comment",
      "type": "TEXT",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "status",
      "type": "VARCHAR(20)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "sender_confirmed",
      "type": "BOOLEAN",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "receiver_confirmed",
      "type": "BOOLEAN",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "created_at",
      "type": "TIMESTAMP",
      "nullable": false,
      "default": "now()",
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "completed_at",
      "type": "TIMESTAMP",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "trades_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "trades_offered_listing_id_fkey",
      "constrained_columns": [
        "offered_listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "trades_receiver_id_fkey",
      "constrained_columns": [
        "receiver_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "trades_requested_listing_id_fkey",
      "constrained_columns": [
        "requested_listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "trades_sender_id_fkey",
      "constrained_columns": [
        "sender_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    }
  ],
  "unique": [],
  "checks": [
    {
      "name": "trades_check",
      "sqltext": "offered_listing_id <> requested_listing_id",
      "comment": null
    },
    {
      "name": "trades_check1",
      "sqltext": "sender_id <> receiver_id",
      "comment": null
    },
    {
      "name": "trades_status_check",
      "sqltext": "status::text = ANY (ARRAY['pending'::character varying, 'accepted'::character varying, 'rejected'::character varying, 'cancelled'::character varying, 'completed'::character varying]::text[])",
      "comment": null
    }
  ],
  "indexes": [
    {
      "name": "ix_trades_offered_listing_id",
      "unique": false,
      "column_names": [
        "offered_listing_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_trades_receiver_id",
      "unique": false,
      "column_names": [
        "receiver_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_trades_requested_listing_id",
      "unique": false,
      "column_names": [
        "requested_listing_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_trades_sender_id",
      "unique": false,
      "column_names": [
        "sender_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_trades_status",
      "unique": false,
      "column_names": [
        "status"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `favorites` — Связь пользователей с сохранёнными объявлениями

Модель: [app/models/favorite.py:7](../../app/models/favorite.py#L7).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| user_id | INTEGER | нет | users.id; ON DELETE CASCADE | — | — | Пользователь-владелец записи |
| listing_id | INTEGER | нет | listings.id; ON DELETE CASCADE | — | — | Объявление; в details одновременно PK и FK |
| created_at | DATETIME | нет |  | — | now() | Момент создания |

**Ограничения ORM:**

- `UniqueConstraint`: `user_id, listing_id`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `listing_id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `user_id`; имя `автоматическое`.

**Индексы ORM:** ix_favorites_user_id (user_id), unique=False; ix_favorites_listing_id (listing_id), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".favorites_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "user_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "listing_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "created_at",
      "type": "TIMESTAMP",
      "nullable": false,
      "default": "now()",
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "favorites_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "favorites_listing_id_fkey",
      "constrained_columns": [
        "listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    },
    {
      "name": "favorites_user_id_fkey",
      "constrained_columns": [
        "user_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    }
  ],
  "unique": [
    {
      "column_names": [
        "user_id",
        "listing_id"
      ],
      "name": "favorites_user_id_listing_id_key",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    }
  ],
  "checks": [],
  "indexes": [
    {
      "name": "favorites_user_id_listing_id_key",
      "unique": true,
      "column_names": [
        "user_id",
        "listing_id"
      ],
      "duplicates_constraint": "favorites_user_id_listing_id_key",
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_favorites_listing_id",
      "unique": false,
      "column_names": [
        "listing_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "ix_favorites_user_id",
      "unique": false,
      "column_names": [
        "user_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `notifications` — Внутренние уведомления об обменах

Модель: [app/models/notification.py:13](../../app/models/notification.py#L13).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| user_id | INTEGER | нет | users.id; ON DELETE CASCADE | — | — | Пользователь-владелец записи |
| trade_id | INTEGER | да | trades.id; ON DELETE SET NULL | — | — | Обмен, к которому относится запись |
| event_type | VARCHAR(50) | нет |  | — | — | Машинный код события |
| message | TEXT | нет |  | — | — | Текст уведомления |
| is_read | BOOLEAN | нет |  | False | — | Признак прочтения |
| created_at | DATETIME | нет |  | — | now() | Момент создания |

**Ограничения ORM:**

- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `trade_id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `user_id`; имя `автоматическое`.

**Индексы ORM:** ix_notifications_user_id (user_id), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".notifications_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "user_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "trade_id",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "event_type",
      "type": "VARCHAR(50)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "message",
      "type": "TEXT",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "is_read",
      "type": "BOOLEAN",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "created_at",
      "type": "TIMESTAMP",
      "nullable": false,
      "default": "now()",
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "notifications_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "notifications_trade_id_fkey",
      "constrained_columns": [
        "trade_id"
      ],
      "referred_schema": "public",
      "referred_table": "trades",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "SET NULL"
      },
      "comment": null
    },
    {
      "name": "notifications_user_id_fkey",
      "constrained_columns": [
        "user_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    }
  ],
  "unique": [],
  "checks": [],
  "indexes": [
    {
      "name": "ix_notifications_user_id",
      "unique": false,
      "column_names": [
        "user_id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `trade_messages` — Переписка двух участников обмена

Модель: [app/models/message.py:9](../../app/models/message.py#L9).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| trade_id | INTEGER | нет | trades.id; ON DELETE CASCADE | — | — | Обмен, к которому относится запись |
| sender_id | INTEGER | нет | users.id; ON DELETE NO ACTION | — | — | Автор предложения или сообщения |
| client_id | CHAR(32) | нет |  | — | — | UUID отправки для защиты от дубликатов при повторе |
| body | TEXT | нет |  | — | — | Текст сообщения |
| created_at | DATETIME | нет |  | — | now() | Момент создания |
| read_at | DATETIME | да |  | — | — | Время прочтения вторым участником |

**Ограничения ORM:**

- `UniqueConstraint`: `trade_id, sender_id, client_id`; имя `uq_message_sender_client`.
- `ForeignKeyConstraint`: `trade_id`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `sender_id`; имя `автоматическое`.
- `CheckConstraint`: `length(trim(body)) BETWEEN 1 AND 2000`; имя `message_body_length`.

**Индексы ORM:** ix_trade_messages_trade_id_id (trade_id, id), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".trade_messages_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "trade_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "sender_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "client_id",
      "type": "UUID",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "body",
      "type": "TEXT",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "created_at",
      "type": "TIMESTAMP",
      "nullable": false,
      "default": "now()",
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "read_at",
      "type": "TIMESTAMP",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "trade_messages_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "trade_messages_sender_id_fkey",
      "constrained_columns": [
        "sender_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "trade_messages_trade_id_fkey",
      "constrained_columns": [
        "trade_id"
      ],
      "referred_schema": "public",
      "referred_table": "trades",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "CASCADE"
      },
      "comment": null
    }
  ],
  "unique": [
    {
      "column_names": [
        "trade_id",
        "sender_id",
        "client_id"
      ],
      "name": "uq_message_sender_client",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    }
  ],
  "checks": [
    {
      "name": "message_body_length",
      "sqltext": "length(TRIM(BOTH FROM body)) >= 1 AND length(TRIM(BOTH FROM body)) <= 2000",
      "comment": null
    }
  ],
  "indexes": [
    {
      "name": "ix_trade_messages_trade_id_id",
      "unique": false,
      "column_names": [
        "trade_id",
        "id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "uq_message_sender_client",
      "unique": true,
      "column_names": [
        "trade_id",
        "sender_id",
        "client_id"
      ],
      "duplicates_constraint": "uq_message_sender_client",
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `reviews` — Оценки участников завершённых обменов

Модель: [app/models/review.py:8](../../app/models/review.py#L8).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| trade_id | INTEGER | нет | trades.id; ON DELETE NO ACTION | — | — | Обмен, к которому относится запись |
| author_id | INTEGER | нет | users.id; ON DELETE NO ACTION | — | — | Автор отзыва |
| recipient_id | INTEGER | нет | users.id; ON DELETE NO ACTION | — | — | Получатель отзыва |
| rating | INTEGER | нет |  | — | — | Целая оценка 1–5 |
| comment | TEXT | да |  | — | — | Необязательный текст отзыва/предложения |
| created_at | DATETIME | нет |  | — | now() | Момент создания |

**Ограничения ORM:**

- `ForeignKeyConstraint`: `recipient_id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `trade_id`; имя `автоматическое`.
- `UniqueConstraint`: `trade_id, author_id`; имя `uq_review_trade_author`.
- `CheckConstraint`: `comment IS NULL OR length(comment) BETWEEN 1 AND 2000`; имя `review_comment_length`.
- `CheckConstraint`: `author_id != recipient_id`; имя `review_not_self`.
- `CheckConstraint`: `rating BETWEEN 1 AND 5`; имя `review_rating_range`.
- `ForeignKeyConstraint`: `author_id`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.

**Индексы ORM:** ix_reviews_recipient_id_id (recipient_id, id), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".reviews_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "trade_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "author_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "recipient_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "rating",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "comment",
      "type": "TEXT",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "created_at",
      "type": "TIMESTAMP",
      "nullable": false,
      "default": "now()",
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "reviews_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "reviews_author_id_fkey",
      "constrained_columns": [
        "author_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "reviews_recipient_id_fkey",
      "constrained_columns": [
        "recipient_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "reviews_trade_id_fkey",
      "constrained_columns": [
        "trade_id"
      ],
      "referred_schema": "public",
      "referred_table": "trades",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    }
  ],
  "unique": [
    {
      "column_names": [
        "trade_id",
        "author_id"
      ],
      "name": "uq_review_trade_author",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    }
  ],
  "checks": [
    {
      "name": "review_comment_length",
      "sqltext": "comment IS NULL OR length(comment) >= 1 AND length(comment) <= 2000",
      "comment": null
    },
    {
      "name": "review_not_self",
      "sqltext": "author_id <> recipient_id",
      "comment": null
    },
    {
      "name": "review_rating_range",
      "sqltext": "rating >= 1 AND rating <= 5",
      "comment": null
    }
  ],
  "indexes": [
    {
      "name": "ix_reviews_recipient_id_id",
      "unique": false,
      "column_names": [
        "recipient_id",
        "id"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "uq_review_trade_author",
      "unique": true,
      "column_names": [
        "trade_id",
        "author_id"
      ],
      "duplicates_constraint": "uq_review_trade_author",
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## `reports` — Жалобы на объявления и решения администратора

Модель: [app/models/report.py:7](../../app/models/report.py#L7).

| Поле | SQL-тип ORM | NULL | PK/FK | ORM default | server_default | Смысл |
|---|---|---|---|---|---|---|
| id | INTEGER | нет | PK  | — | — | Идентификатор записи |
| listing_id | INTEGER | да | listings.id; ON DELETE SET NULL | — | — | Объявление; в details одновременно PK и FK |
| reporter_id | INTEGER | нет | users.id; ON DELETE NO ACTION | — | — | Автор жалобы |
| listing_title | VARCHAR(150) | нет |  | — | — | Снимок названия на момент жалобы |
| reason | TEXT | нет |  | — | — | Текст жалобы |
| status | VARCHAR(20) | нет |  | pending | — | Строковое состояние; допустимые значения в CHECK/схеме |
| response | TEXT | да |  | — | — | Ответ администратора |
| reviewed_by | INTEGER | да | users.id; ON DELETE NO ACTION | — | — | Администратор, принявший решение |
| created_at | DATETIME | нет |  | — | now() | Момент создания |
| reviewed_at | DATETIME | да |  | — | — | Время рассмотрения |

**Ограничения ORM:**

- `UniqueConstraint`: `listing_id, reporter_id`; имя `uq_report_listing_reporter`.
- `ForeignKeyConstraint`: `reporter_id`; имя `автоматическое`.
- `CheckConstraint`: `status IN ('pending','resolved','dismissed')`; имя `report_status`.
- `ForeignKeyConstraint`: `reviewed_by`; имя `автоматическое`.
- `PrimaryKeyConstraint`: `id`; имя `автоматическое`.
- `ForeignKeyConstraint`: `listing_id`; имя `автоматическое`.

**Индексы ORM:** ix_reports_status (status), unique=False

**Сверка имён/NULL:** совпадает с моделью. Типы, defaults и полный набор реальных ограничений приведены ниже; автоматическая сверка здесь не доказывает тождество всей схемы.

<details><summary>Фактическая схема PostgreSQL: все поля, PK/FK, UNIQUE, CHECK и индексы</summary>

```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "default": "nextval('\"public\".reports_id_seq'::regclass)",
      "autoincrement": true,
      "comment": null
    },
    {
      "name": "listing_id",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "reporter_id",
      "type": "INTEGER",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "listing_title",
      "type": "VARCHAR(150)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "reason",
      "type": "TEXT",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "status",
      "type": "VARCHAR(20)",
      "nullable": false,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "response",
      "type": "TEXT",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "reviewed_by",
      "type": "INTEGER",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "created_at",
      "type": "TIMESTAMP",
      "nullable": false,
      "default": "now()",
      "autoincrement": false,
      "comment": null
    },
    {
      "name": "reviewed_at",
      "type": "TIMESTAMP",
      "nullable": true,
      "default": null,
      "autoincrement": false,
      "comment": null
    }
  ],
  "pk": {
    "constrained_columns": [
      "id"
    ],
    "name": "reports_pkey",
    "comment": null,
    "dialect_options": {
      "postgresql_include": []
    }
  },
  "fk": [
    {
      "name": "reports_listing_id_fkey",
      "constrained_columns": [
        "listing_id"
      ],
      "referred_schema": "public",
      "referred_table": "listings",
      "referred_columns": [
        "id"
      ],
      "options": {
        "ondelete": "SET NULL"
      },
      "comment": null
    },
    {
      "name": "reports_reporter_id_fkey",
      "constrained_columns": [
        "reporter_id"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    },
    {
      "name": "reports_reviewed_by_fkey",
      "constrained_columns": [
        "reviewed_by"
      ],
      "referred_schema": "public",
      "referred_table": "users",
      "referred_columns": [
        "id"
      ],
      "options": {},
      "comment": null
    }
  ],
  "unique": [
    {
      "column_names": [
        "listing_id",
        "reporter_id"
      ],
      "name": "uq_report_listing_reporter",
      "comment": null,
      "dialect_options": {
        "postgresql_include": [],
        "postgresql_nulls_not_distinct": false
      }
    }
  ],
  "checks": [
    {
      "name": "report_status",
      "sqltext": "status::text = ANY (ARRAY['pending'::character varying, 'resolved'::character varying, 'dismissed'::character varying]::text[])",
      "comment": null
    }
  ],
  "indexes": [
    {
      "name": "ix_reports_status",
      "unique": false,
      "column_names": [
        "status"
      ],
      "dialect_options": {
        "postgresql_include": []
      }
    },
    {
      "name": "uq_report_listing_reporter",
      "unique": true,
      "column_names": [
        "listing_id",
        "reporter_id"
      ],
      "duplicates_constraint": "uq_report_listing_reporter",
      "dialect_options": {
        "postgresql_include": []
      }
    }
  ]
}
```
</details>

## История миграций

| Ревизия | Родитель | Описание | Файл |
|---|---|---|---|
| `0001_users` | `None` | Baseline for the existing users table, including avatar_url. | [app/database/migrations/versions/0001_existing_users.py:1](../../app/database/migrations/versions/0001_existing_users.py#L1) |
| `aed6ba947c71` | `0001_users` | create remaining tradeloop tables | [app/database/migrations/versions/aed6ba947c71_create_remaining_tradeloop_tables.py:1](../../app/database/migrations/versions/aed6ba947c71_create_remaining_tradeloop_tables.py#L1) |
| `bd2a4820a00a` | `aed6ba947c71` | describe the change | [app/database/migrations/versions/bd2a4820a00a_describe_the_change.py:1](../../app/database/migrations/versions/bd2a4820a00a_describe_the_change.py#L1) |
| `9e8d6db64fa2` | `bd2a4820a00a` | add admin pause flag | [app/database/migrations/versions/9e8d6db64fa2_add_admin_pause_flag.py:1](../../app/database/migrations/versions/9e8d6db64fa2_add_admin_pause_flag.py#L1) |
| `c810d2cb4c96` | `9e8d6db64fa2` | add email verification and password reset fields | [app/database/migrations/versions/c810d2cb4c96_add_email_verification_and_password_.py:1](../../app/database/migrations/versions/c810d2cb4c96_add_email_verification_and_password_.py#L1) |
| `a1d52e3b7890` | `c810d2cb4c96` | Add private text messages for trade participants. | [app/database/migrations/versions/a1d52e3b7890_add_trade_messages.py:1](../../app/database/migrations/versions/a1d52e3b7890_add_trade_messages.py#L1) |
| `b2e63f4c8901` | `a1d52e3b7890` | Add reviews from completed exchanges. | [app/database/migrations/versions/b2e63f4c8901_add_trade_reviews.py:1](../../app/database/migrations/versions/b2e63f4c8901_add_trade_reviews.py#L1) |
| `55409bfb527f` | `b2e63f4c8901` | add listing reports | [app/database/migrations/versions/55409bfb527f_add_listing_reports.py:1](../../app/database/migrations/versions/55409bfb527f_add_listing_reports.py#L1) |

Фактический alembic_version: ['55409bfb527f']. Наличие ревизии не заменяет проверку схемы. Пустая bd2a4820a00a содержит pass. Начальная миграция создаёт users, поэтому на новой БД нужен upgrade, а не безусловный stamp.
