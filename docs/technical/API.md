# Полный справочник API

[Главный документ](../../PROJECT_TECHNICAL_DOCUMENTATION_RU.md#s11)

Источник: OpenAPI текущего приложения + AST обработчиков. JSON-схемы ниже задают все поля и ограничения. Динамические ошибки не перечисляются FastAPI автоматически: к декларациям OpenAPI добавлены явные HTTPException из обработчиков; ошибки вложенных сервисов описаны в главном документе. 401/403 добавляются зависимостями авторизации. Непредвиденный сбой БД/диска может дать 500. Примеры JSON Schema — контракты, а не реальные пользовательские данные.

| Метод | URL | Доступ | Обработчик |
|---|---|---|---|
| POST | `/auth/register` | Публичный | `register` |
| POST | `/auth/login` | Публичный | `login` |
| GET | `/auth/me` | Вошедший активный пользователь | `read_current_user` |
| GET | `/categories` | Публичный | `get_categoriies` |
| POST | `/categories` | Администратор | `create_category` |
| GET | `/subcategories` | Публичный | `get_subcategories` |
| POST | `/subcategories` | Администратор | `create_subcategory` |
| PATCH | `/categories/{category_id}` | Администратор | `update_category` |
| DELETE | `/categories/{category_id}` | Администратор | `delete_category` |
| PATCH | `/subcategories/{subcategory_id}` | Администратор | `update_subcategory` |
| DELETE | `/subcategories/{subcategory_id}` | Администратор | `delete_subcategory` |
| POST | `/listings` | Вошедший активный пользователь | `create_listing` |
| GET | `/listings` | Публичный | `get_listings` |
| GET | `/listings/mine` | Вошедший активный пользователь | `get_my_listings` |
| PATCH | `/listings/{listing_id}/product` | Вошедший активный пользователь | `update_product` |
| PATCH | `/listings/{listing_id}/vehicle` | Вошедший активный пользователь | `update_vehicle` |
| PATCH | `/listings/{listing_id}/property` | Вошедший активный пользователь | `update_property` |
| PATCH | `/listings/{listing_id}/preferences` | Вошедший активный пользователь | `update_preferences` |
| PATCH | `/listings/{listing_id}/status` | Вошедший активный пользователь | `update_listing_status` |
| GET | `/listings/{listing_id}/similar` | Публичный | `get_similar_listings` |
| GET | `/listings/{listing_id}` | Публичный | `get_listing` |
| PATCH | `/listings/{listing_id}` | Вошедший активный пользователь | `update_listing` |
| DELETE | `/listings/{listing_id}` | Вошедший активный пользователь | `delete_listing` |
| POST | `/listings/{listing_id}/images` | Вошедший активный пользователь | `upload_listing_images` |
| DELETE | `/listings/{listing_id}/images/{image_id}` | Вошедший активный пользователь | `delete_listing_image` |
| GET | `/users/me` | Вошедший активный пользователь | `get_my_profile` |
| PATCH | `/users/me` | Вошедший активный пользователь | `update_my_profile` |
| GET | `/users/{user_id}/listings` | Публичный | `get_user_listings` |
| GET | `/users/{user_id}` | Публичный | `get_public_profile` |
| POST | `/users/me/avatar` | Вошедший активный пользователь | `upload_avatar` |
| DELETE | `/users/me/avatar` | Вошедший активный пользователь | `remove_avatar` |
| POST | `/favorites` | Вошедший активный пользователь | `add_favorite` |
| GET | `/favorites` | Вошедший активный пользователь | `get_favorites` |
| DELETE | `/favorites/{listing_id}` | Вошедший активный пользователь | `remove_favorite` |
| GET | `/notifications` | Вошедший активный пользователь | `get_notifications` |
| GET | `/notifications/unread-count` | Вошедший активный пользователь | `get_unread_count` |
| PATCH | `/notifications/read-all` | Вошедший активный пользователь | `mark_all_as_read` |
| PATCH | `/notifications/{notification_id}/read` | Вошедший активный пользователь | `mark_as_read` |
| POST | `/trades` | Вошедший активный пользователь | `send_trade_offer` |
| GET | `/trades` | Вошедший активный пользователь | `get_trades` |
| GET | `/trades/{trade_id}` | Вошедший активный пользователь | `get_trade` |
| GET | `/trades/compare/{first_listing_id}/{second_listing_id}` | Публичный | `compare_listings` |
| PATCH | `/trades/{trade_id}/accept` | Вошедший активный пользователь | `accept_trade` |
| PATCH | `/trades/{trade_id}/reject` | Вошедший активный пользователь | `reject_trade` |
| PATCH | `/trades/{trade_id}/cancel` | Вошедший активный пользователь | `cancel_trade` |
| PATCH | `/trades/{trade_id}/confirm` | Вошедший активный пользователь | `confirm_trade` |
| GET | `/matches/{listing_id}` | Вошедший активный пользователь | `get_matches` |
| GET | `/admin/users` | Администратор | `get_users` |
| PATCH | `/admin/users/{user_id}/status` | Администратор | `change_user_status` |
| GET | `/admin/listings` | Администратор | `get_admin_listings` |
| PATCH | `/admin/listings/{listing_id}/status` | Администратор | `moderate_listing` |
| GET | `/admin/trades` | Администратор | `get_admin_trades` |
| GET | `/admin/statistics` | Администратор | `get_statistics` |
| GET | `/products` | Публичный | `get_products` |
| GET | `/vehicles` | Публичный | `get_vehicles` |
| GET | `/properties` | Публичный | `get_properties` |
| GET | `/assistant/status` | Публичный | `assistant_status` |
| POST | `/assistant/chat` | Вошедший активный пользователь | `chat` |
| POST | `/auth/forgot-password` | Публичный | `forgot_password` |
| POST | `/auth/reset-password` | Публичный | `reset_password` |
| POST | `/auth/request-email-verification` | Вошедший активный пользователь | `request_verification` |
| POST | `/auth/verify-email` | Публичный | `verify_email` |
| GET | `/chat/unread` | Вошедший активный пользователь | `unread_messages` |
| GET | `/trades/{trade_id}/messages` | Вошедший активный пользователь | `get_messages` |
| POST | `/trades/{trade_id}/messages` | Вошедший активный пользователь | `send_message` |
| POST | `/trades/{trade_id}/messages/read` | Вошедший активный пользователь | `read_messages` |
| POST | `/trades/{trade_id}/reviews` | Вошедший активный пользователь | `create_review` |
| GET | `/trades/{trade_id}/reviews` | Вошедший активный пользователь | `trade_reviews` |
| GET | `/users/{user_id}/reviews` | Публичный | `user_reviews` |
| POST | `/listings/{listing_id}/reports` | Вошедший активный пользователь | `create_report` |
| GET | `/reports/mine` | Вошедший активный пользователь | `my_reports` |
| GET | `/admin/reports` | Администратор | `admin_reports` |
| PATCH | `/admin/reports/{report_id}` | Администратор | `decide_report` |
## POST `/auth/register`

**Назначение:** Register — `register`. **Доступ:** Публичный. Источник: [app/routers/auth.py:15](../../app/routers/auth.py#L15).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/UserCreate"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UserResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 409.

**Вызываемые функции и операции (синтаксический список):** `User`, `add`, `commit`, `hash_password`, `or_`, `refresh`, `register`, `rollback`, `scalar`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def register(data: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.scalar(
        select(User).where(
            or_(User.username == data.username, User.email == data.email)
        )
    )
    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Username or email already registered"
        )
    user = User(
        username=data.username,
        email=data.email,
        password_hash=hash_password(data.password)
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Username or email already registered"
        )
    db.refresh(user)
    return user
```
</details>

## POST `/auth/login`

**Назначение:** Login — `login`. **Доступ:** Публичный. Источник: [app/routers/auth.py:44](../../app/routers/auth.py#L44).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/x-www-form-urlencoded": {
      "schema": {
        "$ref": "#/components/schemas/Body_login_auth_login_post"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/Token"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 401, 403.

**Вызываемые функции и операции (синтаксический список):** `Token`, `create_access_token`, `login`, `scalar`, `select`, `verify_password`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.scalar(
        select(User).where(User.username == form.username)
    )
    if user is None or not verify_password(
        form.password, user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Your account is blocked")
    return Token(access_token=create_access_token(user.id, user.token_version))
```
</details>

## GET `/auth/me`

**Назначение:** Read Current User — `read_current_user`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/auth.py:64](../../app/routers/auth.py#L64).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UserResponse"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `read_current_user`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def read_current_user(
    current_user: User = Depends(get_current_user)
):
    return current_user
```
</details>

## GET `/categories`

**Назначение:** Get Categoriies — `get_categoriies`. **Доступ:** Публичный. Источник: [app/routers/categories.py:14](../../app/routers/categories.py#L14).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "items": {
            "$ref": "#/components/schemas/CategoryResponse"
          },
          "type": "array",
          "title": "Response Get Categoriies Categories Get"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `get_categoriies`, `order_by`, `scalars`, `select`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_categoriies(db: Session = Depends(get_db)):
    return db.scalars(
        select(Category).order_by(Category.id)
    ).all()
```
</details>

## POST `/categories`

**Назначение:** Create Category — `create_category`. **Доступ:** Администратор. Источник: [app/routers/categories.py:20](../../app/routers/categories.py#L20).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/CategoryCreate"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/CategoryResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 409.

**Вызываемые функции и операции (синтаксический список):** `Category`, `add`, `commit`, `create_category`, `model_dump`, `refresh`, `rollback`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def create_category(
    data: CategoryCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    category = Category(**data.model_dump())
    db.add(category)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Category name or slug already exists")
    db.refresh(category)
    return category
```
</details>

## GET `/subcategories`

**Назначение:** Get Subcategories — `get_subcategories`. **Доступ:** Публичный. Источник: [app/routers/categories.py:36](../../app/routers/categories.py#L36).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `category_id` | query | False | `{"anyOf": [{"type": "integer"}, {"type": "null"}], "title": "Category Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/SubcategoryResponse"
          },
          "title": "Response Get Subcategories Subcategories Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `get_subcategories`, `order_by`, `scalars`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_subcategories(
    category_id: int | None = None,
    db: Session = Depends(get_db)
):
    query = select(Subcategory).order_by(Subcategory.id)
    if category_id is not None:
        query = query.where(Subcategory.category_id == category_id)
    return db.scalars(query).all()
```
</details>

## POST `/subcategories`

**Назначение:** Create Subcategory — `create_subcategory`. **Доступ:** Администратор. Источник: [app/routers/categories.py:46](../../app/routers/categories.py#L46).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/SubcategoryCreate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/SubcategoryResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404, 409.

**Вызываемые функции и операции (синтаксический список):** `Subcategory`, `add`, `commit`, `create_subcategory`, `get`, `model_dump`, `refresh`, `rollback`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def create_subcategory(
    data: SubcategoryCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    category = db.get(Category, data.category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    subcategory = Subcategory(**data.model_dump())
    db.add(subcategory)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Subcategory already exists or category is unavailable"
        )
    db.refresh(subcategory)
    return subcategory
```
</details>

## PATCH `/categories/{category_id}`

**Назначение:** Update Category — `update_category`. **Доступ:** Администратор. Источник: [app/routers/categories.py:68](../../app/routers/categories.py#L68).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `category_id` | path | True | `{"type": "integer", "title": "Category Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/CategoryUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/CategoryResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404, 409.

**Вызываемые функции и операции (синтаксический список):** `commit`, `refresh`, `rollback`, `scalar`, `select`, `update_category`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_category(
    category_id: int,
    data: CategoryUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    category = db.scalar(
        select(Category).where(Category.id == category_id).with_for_update()
    )
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    category.name = data.name

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Category name already exists"
        )

    db.refresh(category)
    return category
```
</details>

## DELETE `/categories/{category_id}`

**Назначение:** Delete Category — `delete_category`. **Доступ:** Администратор. Источник: [app/routers/categories.py:95](../../app/routers/categories.py#L95).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `category_id` | path | True | `{"type": "integer", "title": "Category Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "204": {
    "description": "Successful Response"
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404, 409.

**Вызываемые функции и операции (синтаксический список):** `Response`, `commit`, `delete`, `delete_category`, `limit`, `rollback`, `scalar`, `select`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    category = db.scalar(
        select(Category).where(Category.id == category_id).with_for_update()
    )
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    subcategory_id = db.scalar(
        select(Subcategory.id).where(
            Subcategory.category_id == category_id
        ).limit(1)
    )
    if subcategory_id is not None:
        raise HTTPException(
            status_code=409,
            detail="Remove unused subcategories first"
        )

    db.delete(category)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Category is used by listings or exchange preferences"
        )
    return Response(status_code=204)
```
</details>

## PATCH `/subcategories/{subcategory_id}`

**Назначение:** Update Subcategory — `update_subcategory`. **Доступ:** Администратор. Источник: [app/routers/categories.py:130](../../app/routers/categories.py#L130).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `subcategory_id` | path | True | `{"type": "integer", "title": "Subcategory Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/SubcategoryUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/SubcategoryResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404, 409.

**Вызываемые функции и операции (синтаксический список):** `commit`, `refresh`, `rollback`, `scalar`, `select`, `update_subcategory`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_subcategory(
    subcategory_id: int,
    data: SubcategoryUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    subcategory = db.scalar(
        select(Subcategory).where(
            Subcategory.id == subcategory_id
        ).with_for_update()
    )
    if subcategory is None:
        raise HTTPException(status_code=404, detail="Subcategory not found")
    subcategory.name = data.name
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Subcategory name already exists in this category"
        )
    db.refresh(subcategory)
    return subcategory
```
</details>

## DELETE `/subcategories/{subcategory_id}`

**Назначение:** Delete Subcategory — `delete_subcategory`. **Доступ:** Администратор. Источник: [app/routers/categories.py:156](../../app/routers/categories.py#L156).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `subcategory_id` | path | True | `{"type": "integer", "title": "Subcategory Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "204": {
    "description": "Successful Response"
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404, 409.

**Вызываемые функции и операции (синтаксический список):** `Response`, `commit`, `delete`, `delete_subcategory`, `rollback`, `scalar`, `select`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def delete_subcategory(
    subcategory_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    subcategory = db.scalar(
        select(Subcategory).where(
            Subcategory.id == subcategory_id
        ).with_for_update()
    )
    if subcategory is None:
        raise HTTPException(status_code=404, detail="Subcategory not found")

    db.delete(subcategory)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Subcategory is used by listings or exchange preferences"
        )
    return Response(status_code=204)
```
</details>

## POST `/listings`

**Назначение:** Create Listing — `create_listing`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:104](../../app/routers/listings.py#L104).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ListingCreate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 400.

**Вызываемые функции и операции (синтаксический список):** `Listing`, `ListingPreference`, `ProductDetail`, `PropertyDetail`, `VehicleDetail`, `add`, `check_category`, `commit`, `create_listing`, `model_dump`, `refresh`, `rollback`, `setattr`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def create_listing(
    data: ListingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    category = check_category(db, data.category_id, data.subcategory_id)
    if category.slug == "products" and data.product is not None:
        details = ProductDetail(**data.product.model_dump())
        detail_field = "product"
    elif category.slug == "vehicles" and data.vehicle is not None:
        details = VehicleDetail(**data.vehicle.model_dump())
        detail_field = "vehicle"
    elif category.slug == "properties" and data.property_detail is not None:
        details = PropertyDetail(**data.property_detail.model_dump())
        detail_field = "property_detail"
    else:
        raise HTTPException(
            status_code=400,
            detail="Details must match the listing category"
        )
    for preference in data.preferences:
        check_category(
            db,
            preference.category_id,
            preference.subcategory_id
        )
    listing = Listing(
        **data.model_dump(
            exclude={"preferences", "product", "vehicle", "property_detail"}
        ),
        owner_id=current_user.id
    )
    setattr(listing, detail_field, details)
    listing.preferences = [
        ListingPreference(**preference.model_dump())
        for preference in data.preferences
    ]
    db.add(listing)
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(listing)
    return listing
```
</details>

## GET `/listings`

**Назначение:** Get Listings — `get_listings`. **Доступ:** Публичный. Источник: [app/routers/listings.py:151](../../app/routers/listings.py#L151).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `search` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 150}, {"type": "null"}], "title": "Search"}` |
| `category_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "Category Id"}` |
| `subcategory_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "Subcategory Id"}` |
| `city` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "City"}` |
| `condition` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 50}, {"type": "null"}], "title": "Condition"}` |
| `min_value` | query | False | `{"anyOf": [{"type": "number", "minimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Min Value"}` |
| `max_value` | query | False | `{"anyOf": [{"type": "number", "minimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Max Value"}` |
| `brand` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "Brand"}` |
| `model` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "Model"}` |
| `min_year` | query | False | `{"anyOf": [{"type": "integer", "minimum": 1800}, {"type": "null"}], "title": "Min Year"}` |
| `max_year` | query | False | `{"anyOf": [{"type": "integer", "minimum": 1800}, {"type": "null"}], "title": "Max Year"}` |
| `min_mileage` | query | False | `{"anyOf": [{"type": "integer", "minimum": 0}, {"type": "null"}], "title": "Min Mileage"}` |
| `max_mileage` | query | False | `{"anyOf": [{"type": "integer", "minimum": 0}, {"type": "null"}], "title": "Max Mileage"}` |
| `fuel_type` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 50}, {"type": "null"}], "title": "Fuel Type"}` |
| `transmission` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 50}, {"type": "null"}], "title": "Transmission"}` |
| `min_area` | query | False | `{"anyOf": [{"type": "number", "exclusiveMinimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Min Area"}` |
| `max_area` | query | False | `{"anyOf": [{"type": "number", "exclusiveMinimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Max Area"}` |
| `rooms` | query | False | `{"anyOf": [{"type": "integer", "minimum": 0}, {"type": "null"}], "title": "Rooms"}` |
| `renovation` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "Renovation"}` |
| `sort` | query | False | `{"enum": ["newest", "oldest", "value_asc", "value_desc"], "type": "string", "default": "newest", "title": "Sort"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingPageResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 422.

**Вызываемые функции и операции (синтаксический список):** `and_`, `any`, `append`, `asc`, `desc`, `get_listings`, `has`, `icontains`, `listing_page`, `or_`, `order_by`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_listings(
    search: str | None = Query(default=None, min_length=1, max_length=150),
    category_id: int | None = Query(default=None, gt=0),
    subcategory_id: int | None = Query(default=None, gt=0),
    city: str | None = Query(default=None, min_length=1, max_length=100),
    condition: str | None = Query(default=None, min_length=1, max_length=50),
    min_value: Decimal | None = Query(default=None, ge=0),
    max_value: Decimal | None = Query(default=None, ge=0),
    brand: str | None = Query(default=None, min_length=1, max_length=100),
    model: str | None = Query(default=None, min_length=1, max_length=100),
    min_year: int | None = Query(default=None, ge=1800),
    max_year: int | None = Query(default=None, ge=1800),
    min_mileage: int | None = Query(default=None, ge=0),
    max_mileage: int | None = Query(default=None, ge=0),
    fuel_type: str | None = Query(default=None, min_length=1, max_length=50),
    transmission: str | None = Query(default=None, min_length=1, max_length=50),
    min_area: Decimal | None = Query(default=None, gt=0),
    max_area: Decimal | None = Query(default=None, gt=0),
    rooms: int | None = Query(default=None, ge=0),
    renovation: str | None = Query(default=None, min_length=1, max_length=100),
    sort: Literal["newest", "oldest", "value_asc", "value_desc"] = "newest",
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    for minimum, maximum, name in (
        (min_value, max_value, "value"), (min_year, max_year, "year"),
        (min_mileage, max_mileage, "mileage"), (min_area, max_area, "area")
    ):
        if minimum is not None and maximum is not None and minimum > maximum:
            raise HTTPException(status_code=422, detail=f"Minimum {name} cannot exceed maximum")
    query = select(Listing).where(Listing.status == "available")
    if search:
        query = query.where(or_(
            Listing.title.icontains(search, autoescape=True),
            Listing.description.icontains(search, autoescape=True)
        ))
    if category_id is not None:
        query = query.where(Listing.category_id == category_id)
    if subcategory_id is not None:
        query = query.where(Listing.subcategory_id == subcategory_id)
    if city:
        query = query.where(Listing.city == city)
    if condition:
        query = query.where(Listing.condition == condition)
    if min_value is not None:
        query = query.where(Listing.estimated_value >= min_value)
    if max_value is not None:
        query = query.where(Listing.estimated_value <= max_value)

    product_filters = []
    vehicle_filters = []
    property_filters = []
    for value, product_column, vehicle_column in (
        (brand, ProductDetail.brand, VehicleDetail.brand),
        (model, ProductDetail.model, VehicleDetail.model)
    ):
        if value:
            product_filters.append(product_column.icontains(value, autoescape=True))
            vehicle_filters.append(vehicle_column.icontains(value, autoescape=True))
    if min_year is not None:
        vehicle_filters.append(VehicleDetail.year >= min_year)
    if max_year is not None:
        vehicle_filters.append(VehicleDetail.year <= max_year)
    if min_mileage is not None:
        vehicle_filters.append(VehicleDetail.mileage >= min_mileage)
    if max_mileage is not None:
        vehicle_filters.append(VehicleDetail.mileage <= max_mileage)
    if fuel_type is not None:
        vehicle_filters.append(VehicleDetail.fuel_type == fuel_type)
    if transmission is not None:
        vehicle_filters.append(VehicleDetail.transmission == transmission)
    vehicle_only = any(value is not None for value in (
        min_year, max_year, min_mileage, max_mileage, fuel_type, transmission
    ))
    if vehicle_only:
        query = query.where(Listing.vehicle.has(and_(*vehicle_filters)))
    elif product_filters:
        query = query.where(or_(
            Listing.product.has(and_(*product_filters)),
            Listing.vehicle.has(and_(*vehicle_filters))
        ))
    if min_area is not None:
        property_filters.append(PropertyDetail.area >= min_area)
    if max_area is not None:
        property_filters.append(PropertyDetail.area <= max_area)
    if rooms is not None:
        property_filters.append(PropertyDetail.rooms == rooms)
    if renovation is not None:
        property_filters.append(PropertyDetail.renovation == renovation)
    if property_filters:
        query = query.where(Listing.property_detail.has(and_(*property_filters)))

    ordering = {
        "newest": Listing.created_at.desc(), "oldest": Listing.created_at.asc(),
        "value_asc": Listing.estimated_value.asc(), "value_desc": Listing.estimated_value.desc()
    }
    query = query.order_by(ordering[sort], Listing.id.desc())
    return listing_page(db, query, limit, offset)
```
</details>

## GET `/listings/mine`

**Назначение:** Get My Listings — `get_my_listings`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:252](../../app/routers/listings.py#L252).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `status` | query | False | `{"anyOf": [{"enum": ["available", "reserved", "paused", "traded"], "type": "string"}, {"type": "null"}], "title": "Status"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingPageResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `desc`, `get_my_listings`, `listing_page`, `order_by`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_my_listings(
    status: ListingStatus | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Listing).where(Listing.owner_id == current_user.id)
    if status is not None:
        query = query.where(Listing.status == status)
    return listing_page(db, query.order_by(Listing.created_at.desc(), Listing.id.desc()), limit, offset)
```
</details>

## PATCH `/listings/{listing_id}/product`

**Назначение:** Update Product — `update_product`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:265](../../app/routers/listings.py#L265).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ProductDetailUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `get_owned_listing`, `update_details`, `update_product`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_product(
    listing_id: int, data: ProductDetailUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    return update_details(db, listing, "product", data, ProductDetailCreate)
```
</details>

## PATCH `/listings/{listing_id}/vehicle`

**Назначение:** Update Vehicle — `update_vehicle`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:273](../../app/routers/listings.py#L273).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/VehicleDetailUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `get_owned_listing`, `update_details`, `update_vehicle`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_vehicle(
    listing_id: int, data: VehicleDetailUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    return update_details(db, listing, "vehicle", data, VehicleDetailCreate)
```
</details>

## PATCH `/listings/{listing_id}/property`

**Назначение:** Update Property — `update_property`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:281](../../app/routers/listings.py#L281).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/PropertyDetailUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `get_owned_listing`, `update_details`, `update_property`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_property(
    listing_id: int, data: PropertyDetailUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    return update_details(db, listing, "property_detail", data, PropertyDetailCreate)
```
</details>

## PATCH `/listings/{listing_id}/preferences`

**Назначение:** Update Preferences — `update_preferences`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:289](../../app/routers/listings.py#L289).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ListingPreferencesUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `ListingPreference`, `check_category`, `get_owned_listing`, `model_dump`, `save_listing`, `update_preferences`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_preferences(
    listing_id: int, data: ListingPreferencesUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    for preference in data.preferences:
        check_category(db, preference.category_id, preference.subcategory_id)
    listing.preferences = [ListingPreference(**item.model_dump()) for item in data.preferences]
    return save_listing(db, listing)
```
</details>

## PATCH `/listings/{listing_id}/status`

**Назначение:** Update Listing Status — `update_listing_status`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:300](../../app/routers/listings.py#L300).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ListingStatusUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 403.

**Вызываемые функции и операции (синтаксический список):** `get_owned_listing`, `save_listing`, `update_listing_status`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_listing_status(
    listing_id: int, data: ListingStatusUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    if listing.is_admin_paused:
        raise HTTPException(
            status_code=403,
            detail="Only an admin can reactivate this listing"
        )
    listing.status = data.status
    return save_listing(db, listing)
```
</details>

## GET `/listings/{listing_id}/similar`

**Назначение:** Get Similar Listings — `get_similar_listings`. **Доступ:** Публичный. Источник: [app/routers/listings.py:314](../../app/routers/listings.py#L314).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 12, "title": "Limit"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/ListingSummary"
          },
          "title": "Response Get Similar Listings Listings  Listing Id  Similar Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `abs`, `all`, `case`, `desc`, `get`, `get_similar_listings`, `limit`, `options`, `order_by`, `scalars`, `select`, `selectinload`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_similar_listings(
    listing_id: int,
    limit: int = Query(default=12, ge=1, le=100),
    db: Session = Depends(get_db)
):
    listing = db.get(Listing, listing_id)
    if listing is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    query = select(Listing).where(
        Listing.id != listing.id,
        Listing.owner_id != listing.owner_id,
        Listing.category_id == listing.category_id,
        Listing.status == "available"
    ).options(selectinload(Listing.images))
    query = query.order_by(
        case((Listing.subcategory_id == listing.subcategory_id, 0), else_=1),
        case((Listing.city == listing.city, 0), else_=1),
        func.abs(Listing.estimated_value - listing.estimated_value),
        Listing.id.desc()
    )
    return db.scalars(query.limit(limit)).all()
```
</details>

## GET `/listings/{listing_id}`

**Назначение:** Get Listing — `get_listing`. **Доступ:** Публичный. Источник: [app/routers/listings.py:337](../../app/routers/listings.py#L337).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `get`, `get_listing`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_listing(listing_id: int,db: Session = Depends(get_db)):
    listing = db.get(Listing, listing_id)
    if listing is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    return listing
```
</details>

## PATCH `/listings/{listing_id}`

**Назначение:** Update Listing — `update_listing`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:344](../../app/routers/listings.py#L344).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ListingUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `get_owned_listing`, `items`, `model_dump`, `save_listing`, `setattr`, `update_listing`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_listing(
    listing_id: int,
    data: ListingUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(listing, field, value)
    return save_listing(db, listing)
```
</details>

## DELETE `/listings/{listing_id}`

**Назначение:** Delete Listing — `delete_listing`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:356](../../app/routers/listings.py#L356).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "204": {
    "description": "Successful Response"
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 409.

**Вызываемые функции и операции (синтаксический список):** `Response`, `commit`, `delete`, `delete_image_file`, `delete_listing`, `get_owned_listing`, `rollback`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def delete_listing(
    listing_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    image_urls = [image.image_url for image in listing.images]
    db.delete(listing)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Listing is referenced by trade history and cannot be deleted"
        )
    for image_url in image_urls:
        delete_image_file(image_url)
    return Response(status_code=204)
```
</details>

## POST `/listings/{listing_id}/images`

**Назначение:** Upload Listing Images — `upload_listing_images`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:381](../../app/routers/listings.py#L381).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "multipart/form-data": {
      "schema": {
        "$ref": "#/components/schemas/Body_upload_listing_images_listings__listing_id__images_post"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/ListingImageResponse"
          },
          "title": "Response Upload Listing Images Listings  Listing Id  Images Post"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 400.

**Вызываемые функции и операции (синтаксический список):** `File`, `ListingImage`, `add`, `append`, `close`, `commit`, `flush`, `get_owned_listing`, `len`, `model_validate`, `rollback`, `save_listing_image`, `unlink`, `upload_listing_images`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
async def upload_listing_images(
    listing_id: int,
    files: list[UploadFile] = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    saved_paths = []
    try:
        listing = get_owned_listing(db, listing_id, current_user)
        if not files or len(listing.images) + len(files) > 10:
            raise HTTPException(
                status_code=400,
                detail="A listing can have up to 10 images"
            )
        images = []
        for file in files:
            path, image_url = await save_listing_image(file)
            saved_paths.append(path)

            image = ListingImage(
                listing_id=listing.id,
                image_url=image_url
            )
            db.add(image)
            images.append(image)
        db.flush()
        result = [
            ListingImageResponse.model_validate(image)
            for image in images
        ]
        db.commit()
        return result
    except Exception:
        db.rollback()
        for path in saved_paths:
            path.unlink(missing_ok=True)
        raise
    finally:
        for file in files:
            await file.close()
```
</details>

## DELETE `/listings/{listing_id}/images/{image_id}`

**Назначение:** Delete Listing Image — `delete_listing_image`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/listings.py:423](../../app/routers/listings.py#L423).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |
| `image_id` | path | True | `{"type": "integer", "title": "Image Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "204": {
    "description": "Successful Response"
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `Response`, `commit`, `delete`, `delete_image_file`, `delete_listing_image`, `get_owned_listing`, `scalar`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def delete_listing_image(
    listing_id: int,
    image_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    get_owned_listing(db, listing_id, current_user)
    image = db.scalar(
        select(ListingImage).where(
            ListingImage.id == image_id,
            ListingImage.listing_id == listing_id
        )
    )
    if image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    image_url = image.image_url
    db.delete(image)
    db.commit()
    delete_image_file(image_url)
    return Response(status_code=204)
```
</details>

## GET `/users/me`

**Назначение:** Get My Profile — `get_my_profile`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/users.py:21](../../app/routers/users.py#L21).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UserResponse"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `get_my_profile`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user
```
</details>

## PATCH `/users/me`

**Назначение:** Update My Profile — `update_my_profile`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/users.py:25](../../app/routers/users.py#L25).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/UserUpdate"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UserResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 409.

**Вызываемые функции и операции (синтаксический список):** `commit`, `execution_options`, `items`, `model_dump`, `refresh`, `rollback`, `scalar`, `select`, `setattr`, `update_my_profile`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def update_my_profile(
    data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    current_user = db.scalar(select(User).where(User.id == current_user.id).with_for_update().execution_options(populate_existing=True))
    changes = data.model_dump(exclude_unset=True)
    if "email" in changes and changes["email"] != current_user.email:
        current_user.is_email_verified = False
        current_user.email_verification_token_hash = None
        current_user.email_verification_expires_at = None
        current_user.password_reset_token_hash = None
        current_user.password_reset_expires_at = None
    for field, value in changes.items():
        setattr(current_user, field, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Username or email already registered"
        )
    db.refresh(current_user)
    return current_user
```
</details>

## GET `/users/{user_id}/listings`

**Назначение:** Get User Listings — `get_user_listings`. **Доступ:** Публичный. Источник: [app/routers/users.py:52](../../app/routers/users.py#L52).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `user_id` | path | True | `{"type": "integer", "title": "User Id"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingPageResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `all`, `count`, `desc`, `get`, `get_user_listings`, `limit`, `offset`, `options`, `order_by`, `scalar`, `scalars`, `select`, `select_from`, `selectinload`, `subquery`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_user_listings(
    user_id: int,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    query = select(Listing).where(
        Listing.owner_id == user_id,
        Listing.status == "available"
    )
    total = db.scalar(select(func.count()).select_from(query.subquery()))
    query = query.options(selectinload(Listing.images))
    query = query.order_by(Listing.created_at.desc(), Listing.id.desc())
    items = db.scalars(query.offset(offset).limit(limit)).all()
    return {"items": items, "total": total, "limit": limit, "offset": offset}
```
</details>

## GET `/users/{user_id}`

**Назначение:** Get Public Profile — `get_public_profile`. **Доступ:** Публичный. Источник: [app/routers/users.py:72](../../app/routers/users.py#L72).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `user_id` | path | True | `{"type": "integer", "title": "User Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UserProfileResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `UserProfileResponse`, `count`, `get`, `get_public_profile`, `or_`, `scalar`, `select`, `select_from`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_public_profile(user_id: int,db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    active_listing_count = db.scalar(
        select(func.count()).select_from(Listing).where(
            Listing.owner_id == user.id,
            Listing.status == "available"
        )
    )
    completed_trade_count = db.scalar(
        select(func.count()).select_from(Trade).where(
            or_(
                Trade.sender_id == user.id,
                Trade.receiver_id == user.id
            ),
            Trade.status == "completed"
        )
    )
    return UserProfileResponse(
        id=user.id,
        username=user.username,
        avatar_url=user.avatar_url,
        created_at=user.created_at,
        active_listing_count=active_listing_count,
        completed_trade_count=completed_trade_count
    )
```
</details>

## POST `/users/me/avatar`

**Назначение:** Upload Avatar — `upload_avatar`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/users.py:110](../../app/routers/users.py#L110).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "multipart/form-data": {
      "schema": {
        "$ref": "#/components/schemas/Body_upload_avatar_users_me_avatar_post"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UserResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `File`, `commit`, `delete_avatar_file`, `execution_options`, `flush`, `model_validate`, `rollback`, `save_avatar_image`, `scalar`, `select`, `upload_avatar`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
async def upload_avatar(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    path, image_url = await save_avatar_image(file)

    try:
        user = db.scalar(
            select(User).where(User.id == current_user.id)
            .with_for_update().execution_options(populate_existing=True)
        )
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")

        old_avatar = user.avatar_url
        user.avatar_url = image_url

        db.flush()
        result = UserResponse.model_validate(user)
        db.commit()

    except Exception:
        db.rollback()
        delete_avatar_file(image_url)
        raise

    delete_avatar_file(old_avatar)
    return result
```
</details>

## DELETE `/users/me/avatar`

**Назначение:** Remove Avatar — `remove_avatar`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/users.py:141](../../app/routers/users.py#L141).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "204": {
    "description": "Successful Response"
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `Response`, `commit`, `delete_avatar_file`, `execution_options`, `remove_avatar`, `rollback`, `scalar`, `select`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def remove_avatar(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user = db.scalar(
        select(User).where(User.id == current_user.id)
        .with_for_update().execution_options(populate_existing=True)
    )
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    old_avatar = user.avatar_url
    user.avatar_url = None
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    delete_avatar_file(old_avatar)
    return Response(status_code=204)
```
</details>

## POST `/favorites`

**Назначение:** Add Favorite — `add_favorite`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/favorites.py:15](../../app/routers/favorites.py#L15).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/FavoriteCreate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/FavoriteResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404, 409.

**Вызываемые функции и операции (синтаксический список):** `Favorite`, `add`, `add_favorite`, `commit`, `get`, `refresh`, `rollback`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def add_favorite(
    data: FavoriteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    listing = db.get(Listing, data.listing_id)
    if listing is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    favorite = Favorite(
        user_id=current_user.id,
        listing_id=data.listing_id
    )
    db.add(favorite)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Listing already saved or no longer exists"
        )
    db.refresh(favorite)
    return favorite
```
</details>

## GET `/favorites`

**Назначение:** Get Favorites — `get_favorites`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/favorites.py:40](../../app/routers/favorites.py#L40).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `category_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "Category Id"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/FavoriteResponse"
          },
          "title": "Response Get Favorites Favorites Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `desc`, `get_favorites`, `has`, `limit`, `offset`, `options`, `order_by`, `scalars`, `select`, `selectinload`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_favorites(
    category_id: int | None = Query(default=None, gt=0),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Favorite).where(
        Favorite.user_id == current_user.id
    )
    if category_id is not None:
        query = query.where(
            Favorite.listing.has(Listing.category_id == category_id)
        )
    query = query.options(
        selectinload(Favorite.listing).selectinload(Listing.images)
    )
    query = query.order_by(Favorite.created_at.desc(), Favorite.id.desc())
    return db.scalars(query.offset(offset).limit(limit)).all()
```
</details>

## DELETE `/favorites/{listing_id}`

**Назначение:** Remove Favorite — `remove_favorite`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/favorites.py:61](../../app/routers/favorites.py#L61).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "204": {
    "description": "Successful Response"
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `Response`, `commit`, `delete`, `remove_favorite`, `scalar`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def remove_favorite(
    listing_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    favorite = db.scalar(
        select(Favorite).where(
            Favorite.user_id == current_user.id,
            Favorite.listing_id == listing_id
        )
    )
    if favorite is None:
        raise HTTPException(status_code=404, detail="Favorite not found")
    db.delete(favorite)
    db.commit()
    return Response(status_code=204)
```
</details>

## GET `/notifications`

**Назначение:** Get Notifications — `get_notifications`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/notifications.py:13](../../app/routers/notifications.py#L13).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `is_read` | query | False | `{"anyOf": [{"type": "boolean"}, {"type": "null"}], "title": "Is Read"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/NotificationResponse"
          },
          "title": "Response Get Notifications Notifications Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `desc`, `get_notifications`, `limit`, `offset`, `order_by`, `scalars`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_notifications(
    is_read: bool | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Notification).where(
        Notification.user_id == current_user.id
    )

    if is_read is not None:
        query = query.where(Notification.is_read == is_read)

    query = query.order_by(
        Notification.created_at.desc(),
        Notification.id.desc()
    )
    return db.scalars(query.offset(offset).limit(limit)).all()
```
</details>

## GET `/notifications/unread-count`

**Назначение:** Get Unread Count — `get_unread_count`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/notifications.py:34](../../app/routers/notifications.py#L34).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UnreadCountResponse"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `UnreadCountResponse`, `count`, `get_unread_count`, `is_`, `scalar`, `select`, `select_from`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_unread_count(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    count = db.scalar(
        select(func.count()).select_from(Notification).where(
            Notification.user_id == current_user.id,
            Notification.is_read.is_(False)
        )
    )
    return UnreadCountResponse(unread_count=count)
```
</details>

## PATCH `/notifications/read-all`

**Назначение:** Mark All As Read — `mark_all_as_read`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/notifications.py:47](../../app/routers/notifications.py#L47).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "204": {
    "description": "Successful Response"
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `Response`, `commit`, `execute`, `is_`, `mark_all_as_read`, `update`, `values`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def mark_all_as_read(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db.execute(
        update(Notification).where(
            Notification.user_id == current_user.id,
            Notification.is_read.is_(False)
        ).values(is_read=True)
    )
    db.commit()
    return Response(status_code=204)
```
</details>

## PATCH `/notifications/{notification_id}/read`

**Назначение:** Mark As Read — `mark_as_read`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/notifications.py:61](../../app/routers/notifications.py#L61).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `notification_id` | path | True | `{"type": "integer", "title": "Notification Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/NotificationResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `commit`, `mark_as_read`, `refresh`, `scalar`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def mark_as_read(
    notification_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    notification = db.scalar(
        select(Notification).where(
            Notification.id == notification_id,
            Notification.user_id == current_user.id
        )
    )
    if notification is None:
        raise HTTPException(status_code=404, detail="Notification not found")
    notification.is_read = True
    db.commit()
    db.refresh(notification)
    return notification
```
</details>

## POST `/trades`

**Назначение:** Send Trade Offer — `send_trade_offer`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/trades.py:16](../../app/routers/trades.py#L16).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/TradeCreate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/TradeResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `commit`, `create_trade`, `refresh`, `rollback`, `send_trade_offer`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def send_trade_offer(
    data: TradeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        trade = create_trade(db, data, current_user)
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(trade)
    return trade
```
</details>

## GET `/trades`

**Назначение:** Get Trades — `get_trades`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/trades.py:31](../../app/routers/trades.py#L31).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `direction` | query | False | `{"anyOf": [{"enum": ["incoming", "outgoing"], "type": "string"}, {"type": "null"}], "title": "Direction"}` |
| `status` | query | False | `{"anyOf": [{"enum": ["pending", "accepted", "rejected", "cancelled", "completed"], "type": "string"}, {"type": "null"}], "title": "Status"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/TradeResponse"
          },
          "title": "Response Get Trades Trades Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `desc`, `get_trades`, `limit`, `offset`, `or_`, `order_by`, `scalars`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_trades(
    direction: Literal["incoming", "outgoing"] | None = None,
    status: TradeStatus | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Trade)
    if direction == "incoming":
        query = query.where(Trade.receiver_id == current_user.id)
    elif direction == "outgoing":
        query = query.where(Trade.sender_id == current_user.id)
    else:
        query = query.where(or_(
            Trade.sender_id == current_user.id,
            Trade.receiver_id == current_user.id
        ))
    if status is not None:
        query = query.where(Trade.status == status)
    query = query.order_by(Trade.created_at.desc(), Trade.id.desc())
    return db.scalars(query.offset(offset).limit(limit)).all()
```
</details>

## GET `/trades/{trade_id}`

**Назначение:** Get Trade — `get_trade`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/trades.py:55](../../app/routers/trades.py#L55).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/TradeResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `get_trade`, `or_`, `scalar`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    trade = db.scalar(
        select(Trade).where(
            Trade.id == trade_id,
            or_(
                Trade.sender_id == current_user.id,
                Trade.receiver_id == current_user.id
            )
        )
    )
    if trade is None:
        raise HTTPException(status_code=404, detail="Trade not found")
    return trade
```
</details>

## GET `/trades/compare/{first_listing_id}/{second_listing_id}`

**Назначение:** Compare Listings — `compare_listings`. **Доступ:** Публичный. Источник: [app/routers/trades.py:77](../../app/routers/trades.py#L77).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `first_listing_id` | path | True | `{"type": "integer", "title": "First Listing Id"}` |
| `second_listing_id` | path | True | `{"type": "integer", "title": "Second Listing Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/FairTradeResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `compare_listings`, `compare_values`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def compare_listings(
    first_listing_id: int,
    second_listing_id: int,
    db: Session = Depends(get_db)
):
    return compare_values(db, first_listing_id, second_listing_id)
```
</details>

## PATCH `/trades/{trade_id}/accept`

**Назначение:** Accept Trade — `accept_trade`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/trades.py:96](../../app/routers/trades.py#L96).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/TradeResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `accept_trade`, `save_trade_action`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def accept_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return save_trade_action(db, trade_id, current_user, "accept")
```
</details>

## PATCH `/trades/{trade_id}/reject`

**Назначение:** Reject Trade — `reject_trade`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/trades.py:104](../../app/routers/trades.py#L104).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/TradeResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `reject_trade`, `save_trade_action`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def reject_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return save_trade_action(db, trade_id, current_user, "reject")
```
</details>

## PATCH `/trades/{trade_id}/cancel`

**Назначение:** Cancel Trade — `cancel_trade`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/trades.py:112](../../app/routers/trades.py#L112).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/TradeResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `cancel_trade`, `save_trade_action`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def cancel_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return save_trade_action(db, trade_id, current_user, "cancel")
```
</details>

## PATCH `/trades/{trade_id}/confirm`

**Назначение:** Confirm Trade — `confirm_trade`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/trades.py:120](../../app/routers/trades.py#L120).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/TradeResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `confirm_trade`, `save_trade_action`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def confirm_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return save_trade_action(db, trade_id, current_user, "confirm")
```
</details>

## GET `/matches/{listing_id}`

**Назначение:** Get Matches — `get_matches`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/matches.py:12](../../app/routers/matches.py#L12).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/MatchResponse"
          },
          "title": "Response Get Matches Matches  Listing Id  Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `find_matches`, `get_matches`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_matches(
    listing_id: int,
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return find_matches(db, listing_id, current_user, limit)
```
</details>

## GET `/admin/users`

**Назначение:** Get Users — `get_users`. **Доступ:** Администратор. Источник: [app/routers/admin.py:25](../../app/routers/admin.py#L25).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/UserResponse"
          },
          "title": "Response Get Users Admin Users Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `desc`, `get_users`, `limit`, `offset`, `order_by`, `scalars`, `select`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_users(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    query = select(User).order_by(User.id.desc())
    return db.scalars(query.offset(offset).limit(limit)).all()
```
</details>

## PATCH `/admin/users/{user_id}/status`

**Назначение:** Change User Status — `change_user_status`. **Доступ:** Администратор. Источник: [app/routers/admin.py:34](../../app/routers/admin.py#L34).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `user_id` | path | True | `{"type": "integer", "title": "User Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/UserStatusUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UserResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 400, 404.

**Вызываемые функции и операции (синтаксический список):** `change_user_status`, `commit`, `execution_options`, `refresh`, `rollback`, `scalar`, `select`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def change_user_status(
    user_id: int,
    data: UserStatusUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    if user_id == admin.id and not data.is_active:
        raise HTTPException(
            status_code=400,
            detail="You cannot block your own account"
        )
    user = db.scalar(
        select(User).where(User.id == user_id).with_for_update()
        .execution_options(populate_existing=True)
    )
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = data.is_active
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(user)
    return user
```
</details>

## GET `/admin/listings`

**Назначение:** Get Admin Listings — `get_admin_listings`. **Доступ:** Администратор. Источник: [app/routers/admin.py:61](../../app/routers/admin.py#L61).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `status` | query | False | `{"anyOf": [{"enum": ["available", "reserved", "paused", "traded"], "type": "string"}, {"type": "null"}], "title": "Status"}` |
| `owner_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "Owner Id"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingPageResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `count`, `desc`, `get_admin_listings`, `limit`, `offset`, `options`, `order_by`, `scalar`, `scalars`, `select`, `select_from`, `selectinload`, `subquery`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_admin_listings(
    status: ListingStatus | None = None,
    owner_id: int | None = Query(default=None, gt=0),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    query = select(Listing)
    if status is not None:
        query = query.where(Listing.status == status)
    if owner_id is not None:
        query = query.where(Listing.owner_id == owner_id)
    total = db.scalar(
        select(func.count()).select_from(query.subquery())
    )
    query = query.options(selectinload(Listing.images))
    query = query.order_by(Listing.created_at.desc(), Listing.id.desc())
    items = db.scalars(query.offset(offset).limit(limit)).all()
    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": offset
    }
```
</details>

## PATCH `/admin/listings/{listing_id}/status`

**Назначение:** Moderate Listing — `moderate_listing`. **Доступ:** Администратор. Источник: [app/routers/admin.py:87](../../app/routers/admin.py#L87).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ListingStatusUpdate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404, 409.

**Вызываемые функции и операции (синтаксический список):** `commit`, `execution_options`, `moderate_listing`, `refresh`, `rollback`, `scalar`, `select`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def moderate_listing(
    listing_id: int,
    data: ListingStatusUpdate,
    db: Session = Depends(get_db)
):
    listing = db.scalar(
        select(Listing).where(Listing.id == listing_id).with_for_update()
        .execution_options(populate_existing=True)
    )
    if listing is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    if listing.status not in ("available", "paused"):
        raise HTTPException(
            status_code=409,
            detail="Reserved or traded listings cannot be moderated this way"
        )
    listing.status = data.status
    listing.is_admin_paused = data.status == "paused"
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(listing)
    return listing
```
</details>

## GET `/admin/trades`

**Назначение:** Get Admin Trades — `get_admin_trades`. **Доступ:** Администратор. Источник: [app/routers/admin.py:114](../../app/routers/admin.py#L114).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `status` | query | False | `{"anyOf": [{"enum": ["pending", "accepted", "rejected", "cancelled", "completed"], "type": "string"}, {"type": "null"}], "title": "Status"}` |
| `user_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "User Id"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/TradeResponse"
          },
          "title": "Response Get Admin Trades Admin Trades Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `desc`, `get_admin_trades`, `limit`, `offset`, `or_`, `order_by`, `scalars`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_admin_trades(
    status: TradeStatus | None = None,
    user_id: int | None = Query(default=None, gt=0),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    query = select(Trade)
    if status is not None:
        query = query.where(Trade.status == status)
    if user_id is not None:
        query = query.where(or_(Trade.sender_id == user_id, Trade.receiver_id == user_id))
    query = query.order_by(Trade.created_at.desc(), Trade.id.desc())
    return db.scalars(query.offset(offset).limit(limit)).all()
```
</details>

## GET `/admin/statistics`

**Назначение:** Get Statistics — `get_statistics`. **Доступ:** Администратор. Источник: [app/routers/admin.py:130](../../app/routers/admin.py#L130).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/AdminStatisticsResponse"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `AdminStatisticsResponse`, `all`, `count`, `desc`, `execute`, `get`, `get_statistics`, `group_by`, `in_`, `order_by`, `outerjoin`, `scalar`, `select`, `select_from`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_statistics(db: Session = Depends(get_db)):
    def count(model, *conditions):
        return db.scalar(
            select(func.count()).select_from(model).where(*conditions)
        )
    categories = db.execute(
        select(Category.id, Category.name, Category.slug, func.count(Listing.id))
        .outerjoin(Listing, Listing.category_id == Category.id)
        .group_by(Category.id, Category.name, Category.slug)
        .order_by(func.count(Listing.id).desc(), Category.id)
    ).all()
    category_counts = {row.slug: row[3] for row in categories}
    return AdminStatisticsResponse(
        users_count=count(User),
        listings_count=count(Listing),
        products_count=category_counts.get("products", 0),
        vehicles_count=category_counts.get("vehicles", 0),
        properties_count=category_counts.get("properties", 0),
        active_trades_count=count(
            Trade, Trade.status.in_(["pending", "accepted"])
        ),
        completed_trades_count=count(
            Trade, Trade.status == "completed"
        ),
        popular_categories=[
            {"category_id": row.id, "name": row.name, "slug": row.slug, "listings_count": row[3]}
            for row in categories if row[3] > 0
        ]
    )
```
</details>

## GET `/products`

**Назначение:** Get Products — `get_products`. **Доступ:** Публичный. Источник: [app/routers/products.py:15](../../app/routers/products.py#L15).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `search` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 150}, {"type": "null"}], "title": "Search"}` |
| `subcategory_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "Subcategory Id"}` |
| `brand` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "Brand"}` |
| `condition` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 50}, {"type": "null"}], "title": "Condition"}` |
| `city` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "City"}` |
| `min_value` | query | False | `{"anyOf": [{"type": "number", "minimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Min Value"}` |
| `max_value` | query | False | `{"anyOf": [{"type": "number", "minimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Max Value"}` |
| `sort` | query | False | `{"enum": ["newest", "oldest", "value_asc", "value_desc"], "type": "string", "default": "newest", "title": "Sort"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingPageResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 422.

**Вызываемые функции и операции (синтаксический список):** `all`, `asc`, `count`, `desc`, `get_products`, `icontains`, `join`, `limit`, `offset`, `options`, `or_`, `order_by`, `scalar`, `scalars`, `select`, `select_from`, `selectinload`, `subquery`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_products(
    search: str | None = Query(default=None, min_length=1, max_length=150),
    subcategory_id: int | None = Query(default=None, gt=0),
    brand: str | None = Query(default=None, min_length=1, max_length=100),
    condition: str | None = Query(default=None, min_length=1, max_length=50),
    city: str | None = Query(default=None, min_length=1, max_length=100),
    min_value: Decimal | None = Query(default=None, ge=0),
    max_value: Decimal | None = Query(default=None, ge=0),
    sort: Literal["newest", "oldest", "value_asc", "value_desc"] = "newest",
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    if min_value is not None and max_value is not None:
        if min_value > max_value:
            raise HTTPException(
                status_code=422,
                detail="Minimum value cannot exceed maximum"
            )
    query = (
        select(Listing)
        .join(Category, Listing.category_id == Category.id)
        .join(ProductDetail, ProductDetail.listing_id == Listing.id)
        .where(
            Category.slug == "products",
            Listing.status == "available"
        )
    )
    if search:
        query = query.where(or_(
            Listing.title.icontains(search, autoescape=True),
            Listing.description.icontains(search, autoescape=True)
        ))
    if subcategory_id is not None:
        query = query.where(Listing.subcategory_id == subcategory_id)
    if brand:
        query = query.where(ProductDetail.brand.icontains(brand, autoescape=True))
    if condition:
        query = query.where(Listing.condition == condition)
    if city:
        query = query.where(Listing.city == city)
    if min_value is not None:
        query = query.where(Listing.estimated_value >= min_value)
    if max_value is not None:
        query = query.where(Listing.estimated_value <= max_value)
    total = db.scalar(
        select(func.count()).select_from(query.subquery())
    )
    ordering = {
        "newest": Listing.created_at.desc(),
        "oldest": Listing.created_at.asc(),
        "value_asc": Listing.estimated_value.asc(),
        "value_desc": Listing.estimated_value.desc()
    }
    query = query.options(selectinload(Listing.images))
    query = query.order_by(ordering[sort], Listing.id.desc())
    items = db.scalars(query.offset(offset).limit(limit)).all()
    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": offset
    }
```
</details>

## GET `/vehicles`

**Назначение:** Get Vehicles — `get_vehicles`. **Доступ:** Публичный. Источник: [app/routers/vehicles.py:15](../../app/routers/vehicles.py#L15).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `search` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 150}, {"type": "null"}], "title": "Search"}` |
| `subcategory_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "Subcategory Id"}` |
| `brand` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "Brand"}` |
| `model` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "Model"}` |
| `min_year` | query | False | `{"anyOf": [{"type": "integer", "minimum": 1800}, {"type": "null"}], "title": "Min Year"}` |
| `max_year` | query | False | `{"anyOf": [{"type": "integer", "minimum": 1800}, {"type": "null"}], "title": "Max Year"}` |
| `min_mileage` | query | False | `{"anyOf": [{"type": "integer", "minimum": 0}, {"type": "null"}], "title": "Min Mileage"}` |
| `max_mileage` | query | False | `{"anyOf": [{"type": "integer", "minimum": 0}, {"type": "null"}], "title": "Max Mileage"}` |
| `fuel_type` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 50}, {"type": "null"}], "title": "Fuel Type"}` |
| `transmission` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 50}, {"type": "null"}], "title": "Transmission"}` |
| `city` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "City"}` |
| `min_value` | query | False | `{"anyOf": [{"type": "number", "minimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Min Value"}` |
| `max_value` | query | False | `{"anyOf": [{"type": "number", "minimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Max Value"}` |
| `sort` | query | False | `{"enum": ["newest", "oldest", "value_asc", "value_desc"], "type": "string", "default": "newest", "title": "Sort"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingPageResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 422.

**Вызываемые функции и операции (синтаксический список):** `all`, `asc`, `count`, `desc`, `get_vehicles`, `icontains`, `join`, `limit`, `offset`, `options`, `or_`, `order_by`, `scalar`, `scalars`, `select`, `select_from`, `selectinload`, `subquery`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_vehicles(
    search: str | None = Query(default=None, min_length=1, max_length=150),
    subcategory_id: int | None = Query(default=None, gt=0),
    brand: str | None = Query(default=None, min_length=1, max_length=100),
    model: str | None = Query(default=None, min_length=1, max_length=100),
    min_year: int | None = Query(default=None, ge=1800),
    max_year: int | None = Query(default=None, ge=1800),
    min_mileage: int | None = Query(default=None, ge=0),
    max_mileage: int | None = Query(default=None, ge=0),
    fuel_type: str | None = Query(default=None, min_length=1, max_length=50),
    transmission: str | None = Query(default=None, min_length=1, max_length=50),
    city: str | None = Query(default=None, min_length=1, max_length=100),
    min_value: Decimal | None = Query(default=None, ge=0),
    max_value: Decimal | None = Query(default=None, ge=0),
    sort: Literal["newest", "oldest", "value_asc", "value_desc"] = "newest",
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    for minimum, maximum, name in (
        (min_value, max_value, "value"),
        (min_year, max_year, "year"),
        (min_mileage, max_mileage, "mileage")
    ):
        if minimum is not None and maximum is not None:
            if minimum > maximum:
                raise HTTPException(
                    status_code=422,
                    detail=f"Minimum {name} cannot exceed maximum"
                )
    query = (
        select(Listing)
        .join(Category, Listing.category_id == Category.id)
        .join(VehicleDetail, VehicleDetail.listing_id == Listing.id)
        .where(
            Category.slug == "vehicles",
            Listing.status == "available"
        )
    )
    if search:
        query = query.where(or_(
            Listing.title.icontains(search, autoescape=True),
            Listing.description.icontains(search, autoescape=True)
        ))
    if subcategory_id is not None:
        query = query.where(Listing.subcategory_id == subcategory_id)
    if brand:
        query = query.where(VehicleDetail.brand.icontains(brand, autoescape=True))
    if model:
        query = query.where(VehicleDetail.model.icontains(model, autoescape=True))
    if min_year is not None:
        query = query.where(VehicleDetail.year >= min_year)
    if max_year is not None:
        query = query.where(VehicleDetail.year <= max_year)
    if min_mileage is not None:
        query = query.where(VehicleDetail.mileage >= min_mileage)
    if max_mileage is not None:
        query = query.where(VehicleDetail.mileage <= max_mileage)
    if fuel_type:
        query = query.where(VehicleDetail.fuel_type == fuel_type)
    if transmission:
        query = query.where(VehicleDetail.transmission == transmission)
    if city:
        query = query.where(Listing.city == city)
    if min_value is not None:
        query = query.where(Listing.estimated_value >= min_value)
    if max_value is not None:
        query = query.where(Listing.estimated_value <= max_value)
    total = db.scalar(
        select(func.count()).select_from(query.subquery())
    )
    ordering = {
        "newest": Listing.created_at.desc(),
        "oldest": Listing.created_at.asc(),
        "value_asc": Listing.estimated_value.asc(),
        "value_desc": Listing.estimated_value.desc()
    }
    query = query.options(selectinload(Listing.images))
    query = query.order_by(ordering[sort], Listing.id.desc())
    items = db.scalars(query.offset(offset).limit(limit)).all()
    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": offset
    }
```
</details>

## GET `/properties`

**Назначение:** Get Properties — `get_properties`. **Доступ:** Публичный. Источник: [app/routers/properties.py:15](../../app/routers/properties.py#L15).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `search` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 150}, {"type": "null"}], "title": "Search"}` |
| `subcategory_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "Subcategory Id"}` |
| `min_area` | query | False | `{"anyOf": [{"type": "number", "exclusiveMinimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Min Area"}` |
| `max_area` | query | False | `{"anyOf": [{"type": "number", "exclusiveMinimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Max Area"}` |
| `rooms` | query | False | `{"anyOf": [{"type": "integer", "minimum": 0}, {"type": "null"}], "title": "Rooms"}` |
| `renovation` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "Renovation"}` |
| `city` | query | False | `{"anyOf": [{"type": "string", "minLength": 1, "maxLength": 100}, {"type": "null"}], "title": "City"}` |
| `min_value` | query | False | `{"anyOf": [{"type": "number", "minimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Min Value"}` |
| `max_value` | query | False | `{"anyOf": [{"type": "number", "minimum": 0.0}, {"type": "string"}, {"type": "null"}], "title": "Max Value"}` |
| `sort` | query | False | `{"enum": ["newest", "oldest", "value_asc", "value_desc"], "type": "string", "default": "newest", "title": "Sort"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ListingPageResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 422.

**Вызываемые функции и операции (синтаксический список):** `all`, `asc`, `count`, `desc`, `get_properties`, `icontains`, `join`, `limit`, `offset`, `options`, `or_`, `order_by`, `scalar`, `scalars`, `select`, `select_from`, `selectinload`, `subquery`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_properties(
    search: str | None = Query(default=None, min_length=1, max_length=150),
    subcategory_id: int | None = Query(default=None, gt=0),
    min_area: Decimal | None = Query(default=None, gt=0),
    max_area: Decimal | None = Query(default=None, gt=0),
    rooms: int | None = Query(default=None, ge=0),
    renovation: str | None = Query(default=None, min_length=1, max_length=100),
    city: str | None = Query(default=None, min_length=1, max_length=100),
    min_value: Decimal | None = Query(default=None, ge=0),
    max_value: Decimal | None = Query(default=None, ge=0),
    sort: Literal["newest", "oldest", "value_asc", "value_desc"] = "newest",
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    for minimum, maximum, name in (
        (min_value, max_value, "value"),
        (min_area, max_area, "area")
    ):
        if minimum is not None and maximum is not None:
            if minimum > maximum:
                raise HTTPException(
                    status_code=422,
                    detail=f"Minimum {name} cannot exceed maximum"
                )

    query = (
        select(Listing)
        .join(Category, Listing.category_id == Category.id)
        .join(PropertyDetail, PropertyDetail.listing_id == Listing.id)
        .where(
            Category.slug == "properties",
            Listing.status == "available"
        )
    )

    if search:
        query = query.where(or_(
            Listing.title.icontains(search, autoescape=True),
            Listing.description.icontains(search, autoescape=True)
        ))
    if subcategory_id is not None:
        query = query.where(Listing.subcategory_id == subcategory_id)
    if min_area is not None:
        query = query.where(PropertyDetail.area >= min_area)
    if max_area is not None:
        query = query.where(PropertyDetail.area <= max_area)
    if rooms is not None:
        query = query.where(PropertyDetail.rooms == rooms)
    if renovation:
        query = query.where(PropertyDetail.renovation == renovation)
    if city:
        query = query.where(Listing.city == city)
    if min_value is not None:
        query = query.where(Listing.estimated_value >= min_value)
    if max_value is not None:
        query = query.where(Listing.estimated_value <= max_value)

    total = db.scalar(
        select(func.count()).select_from(query.subquery())
    )

    ordering = {
        "newest": Listing.created_at.desc(),
        "oldest": Listing.created_at.asc(),
        "value_asc": Listing.estimated_value.asc(),
        "value_desc": Listing.estimated_value.desc()
    }

    query = query.options(selectinload(Listing.images))
    query = query.order_by(ordering[sort], Listing.id.desc())
    items = db.scalars(query.offset(offset).limit(limit)).all()

    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": offset
    }
```
</details>

## GET `/assistant/status`

**Назначение:** Assistant Status — `assistant_status`. **Доступ:** Публичный. Источник: [app/routers/assistant.py:13](../../app/routers/assistant.py#L13).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/AssistantStatus"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `AssistantStatus`, `assistant_status`, `configured`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def assistant_status():
    return AssistantStatus(configured=configured())
```
</details>

## POST `/assistant/chat`

**Назначение:** Chat — `chat`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/assistant.py:18](../../app/routers/assistant.py#L18).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/AssistantRequest"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/AssistantResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `answer_question`, `chat`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def chat(data: AssistantRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return answer_question(db, user, data)
```
</details>

## POST `/auth/forgot-password`

**Назначение:** Forgot Password — `forgot_password`. **Доступ:** Публичный. Источник: [app/routers/account.py:19](../../app/routers/account.py#L19).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/PasswordResetEmail"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/AccountAction"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `AccountAction`, `add_task`, `check_delivery`, `client_ip`, `forgot_password`, `issue_token`, `limit_account_action`, `reset_recipient`, `str`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def forgot_password(data: PasswordResetEmail, request: Request, background: BackgroundTasks, db: Session = Depends(get_db)):
    check_delivery()
    limit_account_action("reset_email", client_ip(request), str(data.email))
    user_id = reset_recipient(db, str(data.email))
    recipient, raw_token = issue_token(db, user_id, "reset") if user_id is not None else (None, None)
    background.add_task(deliver_account_email, recipient, "reset", raw_token, data.language)
    return AccountAction(message="reset_email_requested", delivery=settings.EMAIL_DELIVERY)
```
</details>

## POST `/auth/reset-password`

**Назначение:** Reset Password — `reset_password`. **Доступ:** Публичный. Источник: [app/routers/account.py:29](../../app/routers/account.py#L29).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/PasswordReset"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/AccountAction"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `AccountAction`, `client_ip`, `consume_token`, `limit_account_action`, `reset_password`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def reset_password(data: PasswordReset, request: Request, db: Session = Depends(get_db)):
    limit_account_action("reset_token", client_ip(request))
    consume_token(db, data.token, "reset", data.new_password)
    return AccountAction(message="password_reset_complete")
```
</details>

## POST `/auth/request-email-verification`

**Назначение:** Request Verification — `request_verification`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/account.py:36](../../app/routers/account.py#L36).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/EmailLanguage"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/AccountAction"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `AccountAction`, `add_task`, `check_delivery`, `client_ip`, `issue_token`, `limit_account_action`, `request_verification`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def request_verification(data: EmailLanguage, request: Request, background: BackgroundTasks, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    check_delivery()
    limit_account_action("verify_email", client_ip(request), user.email)
    recipient, raw_token = issue_token(db, user.id, "verify")
    background.add_task(deliver_account_email, recipient, "verify", raw_token, data.language)
    return AccountAction(message="verification_email_requested", delivery=settings.EMAIL_DELIVERY)
```
</details>

## POST `/auth/verify-email`

**Назначение:** Verify Email — `verify_email`. **Доступ:** Публичный. Источник: [app/routers/account.py:45](../../app/routers/account.py#L45).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/AccountToken"
      }
    }
  },
  "required": true
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/AccountAction"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `AccountAction`, `client_ip`, `consume_token`, `limit_account_action`, `verify_email`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def verify_email(data: AccountToken, request: Request, db: Session = Depends(get_db)):
    limit_account_action("verify_token", client_ip(request))
    consume_token(db, data.token, "verify")
    return AccountAction(message="email_verified")
```
</details>

## GET `/chat/unread`

**Назначение:** Unread Messages — `unread_messages`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/messages.py:25](../../app/routers/messages.py#L25).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| — | — | — | Параметров нет |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/UnreadMessages"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `UnreadMessages`, `all`, `count`, `dict`, `execute`, `group_by`, `is_`, `join`, `or_`, `select`, `sum`, `unread_messages`, `values`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def unread_messages(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rows = db.execute(select(TradeMessage.trade_id, func.count(TradeMessage.id)).join(Trade, Trade.id == TradeMessage.trade_id).where(
        or_(Trade.sender_id == user.id, Trade.receiver_id == user.id),
        TradeMessage.sender_id != user.id, TradeMessage.read_at.is_(None)
    ).group_by(TradeMessage.trade_id)).all()
    counts = dict(rows)
    return UnreadMessages(total=sum(counts.values()), trades=counts)
```
</details>

## GET `/trades/{trade_id}/messages`

**Назначение:** Get Messages — `get_messages`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/messages.py:35](../../app/routers/messages.py#L35).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |
| `before_id` | query | False | `{"anyOf": [{"type": "integer", "exclusiveMinimum": 0}, {"type": "null"}], "title": "Before Id"}` |
| `after_id` | query | False | `{"anyOf": [{"type": "integer", "minimum": 0}, {"type": "null"}], "title": "After Id"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 50, "title": "Limit"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/MessageResponse"
          },
          "title": "Response Get Messages Trades  Trade Id  Messages Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 422.

**Вызываемые функции и операции (синтаксический список):** `all`, `desc`, `get_messages`, `limit`, `list`, `order_by`, `participant_trade`, `reversed`, `scalars`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def get_messages(trade_id: int, before_id: int | None = Query(default=None, gt=0), after_id: int | None = Query(default=None, ge=0),
                 limit: int = Query(default=50, ge=1, le=100), db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    participant_trade(db, trade_id, user)
    if before_id is not None and after_id is not None:
        raise HTTPException(422, detail="Use before_id or after_id")
    query = select(TradeMessage).where(TradeMessage.trade_id == trade_id)
    if after_id is not None:
        return db.scalars(query.where(TradeMessage.id > after_id).order_by(TradeMessage.id).limit(limit)).all()
    if before_id is not None:
        query = query.where(TradeMessage.id < before_id)
    rows = db.scalars(query.order_by(TradeMessage.id.desc()).limit(limit)).all()
    return list(reversed(rows))
```
</details>

## POST `/trades/{trade_id}/messages`

**Назначение:** Send Message — `send_message`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/messages.py:50](../../app/routers/messages.py#L50).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/MessageCreate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/MessageResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 403, 409.

**Вызываемые функции и операции (синтаксический список):** `TradeMessage`, `add`, `commit`, `get`, `participant_trade`, `refresh`, `scalar`, `select`, `send_message`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def send_message(trade_id: int, data: MessageCreate, response: Response, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    trade = participant_trade(db, trade_id, user, lock=True)
    other_id = trade.receiver_id if trade.sender_id == user.id else trade.sender_id
    other = db.get(User, other_id)
    if other is None or not other.is_active:
        raise HTTPException(403, detail="Chat participant unavailable")
    previous = db.scalar(select(TradeMessage).where(TradeMessage.trade_id == trade_id, TradeMessage.sender_id == user.id, TradeMessage.client_id == data.client_id))
    if previous is not None:
        if previous.trade_id != trade_id or previous.body != data.body:
            raise HTTPException(409, detail="Message request already used")
        response.status_code = 200
        return previous
    message = TradeMessage(trade_id=trade_id, sender_id=user.id, body=data.body, client_id=data.client_id)
    db.add(message)
    db.commit()
    db.refresh(message)
    return message
```
</details>

## POST `/trades/{trade_id}/messages/read`

**Назначение:** Read Messages — `read_messages`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/messages.py:70](../../app/routers/messages.py#L70).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/MessageRead"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "204": {
    "description": "Successful Response"
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `Response`, `commit`, `execute`, `is_`, `now`, `participant_trade`, `read_messages`, `scalar`, `select`, `update`, `values`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def read_messages(trade_id: int, data: MessageRead, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    participant_trade(db, trade_id, user)
    if db.scalar(select(TradeMessage.id).where(TradeMessage.id == data.through_id, TradeMessage.trade_id == trade_id)) is None:
        raise HTTPException(404, detail="Message not found")
    db.execute(update(TradeMessage).where(TradeMessage.trade_id == trade_id, TradeMessage.id <= data.through_id,
        TradeMessage.sender_id != user.id, TradeMessage.read_at.is_(None)).values(read_at=func.now()))
    db.commit()
    return Response(status_code=204)
```
</details>

## POST `/trades/{trade_id}/reviews`

**Назначение:** Create Review — `create_review`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/reviews.py:16](../../app/routers/reviews.py#L16).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ReviewCreate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ReviewResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 409.

**Вызываемые функции и операции (синтаксический список):** `Review`, `add`, `commit`, `create_review`, `joinedload`, `options`, `participant_trade`, `rollback`, `scalar`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def create_review(trade_id: int, data: ReviewCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    trade = participant_trade(db, trade_id, user, lock=True)
    if trade.status != "completed":
        raise HTTPException(409, detail="Reviews require a completed exchange")
    if db.scalar(select(Review.id).where(Review.trade_id == trade_id, Review.author_id == user.id)) is not None:
        raise HTTPException(409, detail="Review already submitted")
    recipient_id = trade.receiver_id if user.id == trade.sender_id else trade.sender_id
    review = Review(trade_id=trade_id, author_id=user.id, recipient_id=recipient_id, rating=data.rating, comment=data.comment)
    db.add(review)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, detail="Review already submitted")
    return db.scalar(select(Review).where(Review.id == review.id).options(joinedload(Review.author)))
```
</details>

## GET `/trades/{trade_id}/reviews`

**Назначение:** Trade Reviews — `trade_reviews`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/reviews.py:34](../../app/routers/reviews.py#L34).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `trade_id` | path | True | `{"type": "integer", "title": "Trade Id"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/ReviewResponse"
          },
          "title": "Response Trade Reviews Trades  Trade Id  Reviews Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `joinedload`, `options`, `order_by`, `participant_trade`, `scalars`, `select`, `trade_reviews`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def trade_reviews(trade_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    participant_trade(db, trade_id, user)
    return db.scalars(select(Review).where(Review.trade_id == trade_id).options(joinedload(Review.author)).order_by(Review.id)).all()
```
</details>

## GET `/users/{user_id}/reviews`

**Назначение:** User Reviews — `user_reviews`. **Доступ:** Публичный. Источник: [app/routers/reviews.py:40](../../app/routers/reviews.py#L40).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `user_id` | path | True | `{"type": "integer", "title": "User Id"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 10, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ReviewPage"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404.

**Вызываемые функции и операции (синтаксический список):** `ReviewPage`, `all`, `avg`, `count`, `desc`, `execute`, `float`, `get`, `joinedload`, `limit`, `offset`, `one`, `options`, `order_by`, `round`, `scalars`, `select`, `user_reviews`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def user_reviews(user_id: int, limit: int = Query(default=10, ge=1, le=100), offset: int = Query(default=0, ge=0), db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise HTTPException(404, detail="User not found")
    total, average = db.execute(select(func.count(Review.id), func.avg(Review.rating)).where(Review.recipient_id == user_id)).one()
    items = db.scalars(select(Review).where(Review.recipient_id == user_id).options(joinedload(Review.author))
        .order_by(Review.id.desc()).offset(offset).limit(limit)).all()
    return ReviewPage(items=items, total=total, average_rating=round(float(average), 2) if average is not None else None, limit=limit, offset=offset)
```
</details>

## POST `/listings/{listing_id}/reports`

**Назначение:** Create Report — `create_report`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/reports.py:16](../../app/routers/reports.py#L16).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `listing_id` | path | True | `{"type": "integer", "title": "Listing Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ReportCreate"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "201": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ReportResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 400, 404, 409.

**Вызываемые функции и операции (синтаксический список):** `Report`, `add`, `commit`, `create_report`, `refresh`, `scalar`, `select`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def create_report(listing_id: int,data: ReportCreate,db: Session=Depends(get_db),user: User=Depends(get_current_user)):
    listing = db.scalar(select(Listing).where(Listing.id==listing_id).with_for_update())
    if listing is None: raise HTTPException(404,detail='Listing not found')
    if listing.owner_id==user.id: raise HTTPException(400,detail='Cannot report your own listing')
    if db.scalar(select(Report.id).where(Report.listing_id==listing_id,Report.reporter_id==user.id)):
        raise HTTPException(409,detail='Report already submitted')
    report=Report(listing_id=listing_id,listing_title=listing.title,reporter_id=user.id,reason=data.reason)
    db.add(report);db.commit();db.refresh(report)
    return report
```
</details>

## GET `/reports/mine`

**Назначение:** My Reports — `my_reports`. **Доступ:** Вошедший активный пользователь. Источник: [app/routers/reports.py:27](../../app/routers/reports.py#L27).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/ReportResponse"
          },
          "title": "Response My Reports Reports Mine Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `all`, `desc`, `limit`, `my_reports`, `offset`, `order_by`, `scalars`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def my_reports(limit: int=Query(20,ge=1,le=100),offset: int=Query(0,ge=0),db: Session=Depends(get_db),user: User=Depends(get_current_user)):
    return db.scalars(select(Report).where(Report.reporter_id==user.id).order_by(Report.id.desc()).offset(offset).limit(limit)).all()
```
</details>

## GET `/admin/reports`

**Назначение:** Admin Reports — `admin_reports`. **Доступ:** Администратор. Источник: [app/routers/reports.py:31](../../app/routers/reports.py#L31).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `status` | query | False | `{"anyOf": [{"enum": ["pending", "resolved", "dismissed"], "type": "string"}, {"type": "null"}], "title": "Status"}` |
| `limit` | query | False | `{"type": "integer", "maximum": 100, "minimum": 1, "default": 20, "title": "Limit"}` |
| `offset` | query | False | `{"type": "integer", "minimum": 0, "default": 0, "title": "Offset"}` |

### Request Body

```json
{
  "description": "Тело не требуется"
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "type": "array",
          "items": {
            "$ref": "#/components/schemas/ReportResponse"
          },
          "title": "Response Admin Reports Admin Reports Get"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: проверить вложенные сервисы / зависимости.

**Вызываемые функции и операции (синтаксический список):** `admin_reports`, `all`, `desc`, `limit`, `offset`, `order_by`, `scalars`, `select`, `where`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def admin_reports(status: Literal['pending','resolved','dismissed']|None=None,limit: int=Query(20,ge=1,le=100),offset: int=Query(0,ge=0),db: Session=Depends(get_db),admin: User=Depends(require_admin)):
    query=select(Report)
    if status: query=query.where(Report.status==status)
    return db.scalars(query.order_by(Report.id.desc()).offset(offset).limit(limit)).all()
```
</details>

## PATCH `/admin/reports/{report_id}`

**Назначение:** Decide Report — `decide_report`. **Доступ:** Администратор. Источник: [app/routers/reports.py:37](../../app/routers/reports.py#L37).

### Path и Query параметры

| Имя | Где | Обязателен | Схема / default / ограничения |
|---|---|---|---|
| `report_id` | path | True | `{"type": "integer", "title": "Report Id"}` |

### Request Body

```json
{
  "required": true,
  "content": {
    "application/json": {
      "schema": {
        "$ref": "#/components/schemas/ReportDecision"
      }
    }
  }
}
```

### Response и коды OpenAPI

```json
{
  "200": {
    "description": "Successful Response",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/ReportResponse"
        }
      }
    }
  },
  "422": {
    "description": "Validation Error",
    "content": {
      "application/json": {
        "schema": {
          "$ref": "#/components/schemas/HTTPValidationError"
        }
      }
    }
  }
}
```

Явные прикладные ошибки обработчика: 404, 409.

**Вызываемые функции и операции (синтаксический список):** `commit`, `decide_report`, `now`, `refresh`, `scalar`, `select`, `where`, `with_for_update`.

<details><summary>Реальная реализация: проверки, запросы и изменения</summary>

```python
def decide_report(report_id: int,data: ReportDecision,db: Session=Depends(get_db),admin: User=Depends(require_admin)):
    report=db.scalar(select(Report).where(Report.id==report_id).with_for_update())
    if report is None: raise HTTPException(404,detail='Report not found')
    if report.status!='pending': raise HTTPException(409,detail='Report already reviewed')
    report.status=data.status;report.response=data.response;report.reviewed_by=admin.id;report.reviewed_at=datetime.now(timezone.utc)
    db.commit();db.refresh(report)
    return report
```
</details>

## Полные схемы запросов и ответов

Здесь раскрываются все `$ref` из контрактов выше; required задаёт обязательные поля, anyOf с null — nullable, enum — допустимые значения. Сериализатор FastAPI исключает поля, отсутствующие в response_model.

### `AccountAction`

```json
{
  "properties": {
    "message": {
      "type": "string",
      "title": "Message"
    },
    "delivery": {
      "anyOf": [
        {
          "type": "string",
          "enum": [
            "local",
            "smtp"
          ]
        },
        {
          "type": "null"
        }
      ],
      "title": "Delivery"
    }
  },
  "type": "object",
  "required": [
    "message"
  ],
  "title": "AccountAction"
}
```

### `AccountToken`

```json
{
  "properties": {
    "token": {
      "type": "string",
      "maxLength": 43,
      "minLength": 43,
      "pattern": "^[A-Za-z0-9_-]+$",
      "title": "Token"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "token"
  ],
  "title": "AccountToken"
}
```

### `AdminStatisticsResponse`

```json
{
  "properties": {
    "users_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Users Count"
    },
    "listings_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Listings Count"
    },
    "products_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Products Count"
    },
    "vehicles_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Vehicles Count"
    },
    "properties_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Properties Count"
    },
    "active_trades_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Active Trades Count"
    },
    "completed_trades_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Completed Trades Count"
    },
    "popular_categories": {
      "items": {
        "$ref": "#/components/schemas/CategoryStatisticsResponse"
      },
      "type": "array",
      "title": "Popular Categories"
    }
  },
  "type": "object",
  "required": [
    "users_count",
    "listings_count",
    "products_count",
    "vehicles_count",
    "properties_count",
    "active_trades_count",
    "completed_trades_count"
  ],
  "title": "AdminStatisticsResponse"
}
```

### `AssistantRequest`

```json
{
  "properties": {
    "message": {
      "type": "string",
      "maxLength": 2000,
      "minLength": 1,
      "title": "Message"
    },
    "history": {
      "items": {
        "$ref": "#/components/schemas/ChatMessage"
      },
      "type": "array",
      "maxItems": 10,
      "title": "History"
    },
    "language": {
      "type": "string",
      "enum": [
        "en",
        "ru",
        "tg"
      ],
      "title": "Language",
      "default": "ru"
    },
    "listing_id": {
      "anyOf": [
        {
          "type": "integer",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Listing Id"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "message"
  ],
  "title": "AssistantRequest"
}
```

### `AssistantResponse`

```json
{
  "properties": {
    "answer": {
      "type": "string",
      "title": "Answer"
    },
    "listings": {
      "items": {
        "$ref": "#/components/schemas/ListingSummary"
      },
      "type": "array",
      "title": "Listings"
    }
  },
  "type": "object",
  "required": [
    "answer"
  ],
  "title": "AssistantResponse"
}
```

### `AssistantStatus`

```json
{
  "properties": {
    "configured": {
      "type": "boolean",
      "title": "Configured"
    }
  },
  "type": "object",
  "required": [
    "configured"
  ],
  "title": "AssistantStatus"
}
```

### `Body_login_auth_login_post`

```json
{
  "properties": {
    "grant_type": {
      "anyOf": [
        {
          "type": "string",
          "pattern": "^password$"
        },
        {
          "type": "null"
        }
      ],
      "title": "Grant Type"
    },
    "username": {
      "type": "string",
      "title": "Username"
    },
    "password": {
      "type": "string",
      "format": "password",
      "title": "Password"
    },
    "scope": {
      "type": "string",
      "title": "Scope",
      "default": ""
    },
    "client_id": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Client Id"
    },
    "client_secret": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "format": "password",
      "title": "Client Secret"
    }
  },
  "type": "object",
  "required": [
    "username",
    "password"
  ],
  "title": "Body_login_auth_login_post"
}
```

### `Body_upload_avatar_users_me_avatar_post`

```json
{
  "properties": {
    "file": {
      "type": "string",
      "contentMediaType": "application/octet-stream",
      "title": "File"
    }
  },
  "type": "object",
  "required": [
    "file"
  ],
  "title": "Body_upload_avatar_users_me_avatar_post"
}
```

### `Body_upload_listing_images_listings__listing_id__images_post`

```json
{
  "properties": {
    "files": {
      "items": {
        "type": "string",
        "contentMediaType": "application/octet-stream"
      },
      "type": "array",
      "title": "Files"
    }
  },
  "type": "object",
  "required": [
    "files"
  ],
  "title": "Body_upload_listing_images_listings__listing_id__images_post"
}
```

### `CategoryCreate`

```json
{
  "properties": {
    "name": {
      "type": "string",
      "maxLength": 100,
      "minLength": 1,
      "title": "Name"
    },
    "slug": {
      "type": "string",
      "enum": [
        "products",
        "vehicles",
        "properties"
      ],
      "title": "Slug"
    }
  },
  "type": "object",
  "required": [
    "name",
    "slug"
  ],
  "title": "CategoryCreate"
}
```

### `CategoryResponse`

```json
{
  "properties": {
    "name": {
      "type": "string",
      "maxLength": 100,
      "minLength": 1,
      "title": "Name"
    },
    "slug": {
      "type": "string",
      "enum": [
        "products",
        "vehicles",
        "properties"
      ],
      "title": "Slug"
    },
    "id": {
      "type": "integer",
      "title": "Id"
    }
  },
  "type": "object",
  "required": [
    "name",
    "slug",
    "id"
  ],
  "title": "CategoryResponse"
}
```

### `CategoryStatisticsResponse`

```json
{
  "properties": {
    "category_id": {
      "type": "integer",
      "title": "Category Id"
    },
    "name": {
      "type": "string",
      "title": "Name"
    },
    "slug": {
      "type": "string",
      "title": "Slug"
    },
    "listings_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Listings Count"
    }
  },
  "type": "object",
  "required": [
    "category_id",
    "name",
    "slug",
    "listings_count"
  ],
  "title": "CategoryStatisticsResponse"
}
```

### `CategoryUpdate`

```json
{
  "properties": {
    "name": {
      "type": "string",
      "maxLength": 100,
      "minLength": 1,
      "title": "Name"
    }
  },
  "type": "object",
  "required": [
    "name"
  ],
  "title": "CategoryUpdate"
}
```

### `ChatMessage`

```json
{
  "properties": {
    "role": {
      "type": "string",
      "enum": [
        "user",
        "assistant"
      ],
      "title": "Role"
    },
    "content": {
      "type": "string",
      "maxLength": 4000,
      "minLength": 1,
      "title": "Content"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "role",
    "content"
  ],
  "title": "ChatMessage"
}
```

### `EmailLanguage`

```json
{
  "properties": {
    "language": {
      "type": "string",
      "enum": [
        "en",
        "ru",
        "tg"
      ],
      "title": "Language",
      "default": "ru"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "title": "EmailLanguage"
}
```

### `FairTradeResponse`

```json
{
  "properties": {
    "offered_value": {
      "type": "string",
      "title": "Offered Value"
    },
    "requested_value": {
      "type": "string",
      "title": "Requested Value"
    },
    "value_difference": {
      "type": "string",
      "title": "Value Difference"
    },
    "percentage_difference": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Percentage Difference"
    },
    "closeness_score": {
      "type": "integer",
      "maximum": 100.0,
      "minimum": 0.0,
      "title": "Closeness Score"
    },
    "currency": {
      "type": "string",
      "const": "USD",
      "title": "Currency",
      "default": "USD"
    }
  },
  "type": "object",
  "required": [
    "offered_value",
    "requested_value",
    "value_difference",
    "percentage_difference",
    "closeness_score"
  ],
  "title": "FairTradeResponse"
}
```

### `FavoriteCreate`

```json
{
  "properties": {
    "listing_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Listing Id"
    }
  },
  "type": "object",
  "required": [
    "listing_id"
  ],
  "title": "FavoriteCreate"
}
```

### `FavoriteResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "listing": {
      "$ref": "#/components/schemas/ListingSummary"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    }
  },
  "type": "object",
  "required": [
    "id",
    "listing",
    "created_at"
  ],
  "title": "FavoriteResponse"
}
```

### `HTTPValidationError`

```json
{
  "properties": {
    "detail": {
      "items": {
        "$ref": "#/components/schemas/ValidationError"
      },
      "type": "array",
      "title": "Detail"
    }
  },
  "type": "object",
  "title": "HTTPValidationError"
}
```

### `ListingCreate`

```json
{
  "properties": {
    "title": {
      "type": "string",
      "maxLength": 150,
      "minLength": 3,
      "title": "Title"
    },
    "description": {
      "type": "string",
      "maxLength": 10000,
      "minLength": 10,
      "title": "Description"
    },
    "category_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Category Id"
    },
    "subcategory_id": {
      "anyOf": [
        {
          "type": "integer",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Subcategory Id"
    },
    "estimated_value": {
      "anyOf": [
        {
          "type": "number",
          "minimum": 0.0
        },
        {
          "type": "string"
        }
      ],
      "title": "Estimated Value"
    },
    "city": {
      "type": "string",
      "maxLength": 100,
      "minLength": 1,
      "title": "City"
    },
    "condition": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Condition"
    },
    "preferences": {
      "items": {
        "$ref": "#/components/schemas/ListingPreferenceCreate"
      },
      "type": "array",
      "title": "Preferences"
    },
    "product": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/ProductDetailCreate"
        },
        {
          "type": "null"
        }
      ]
    },
    "vehicle": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/VehicleDetailCreate"
        },
        {
          "type": "null"
        }
      ]
    },
    "property_detail": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/PropertyDetailCreate"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "type": "object",
  "required": [
    "title",
    "description",
    "category_id",
    "estimated_value",
    "city"
  ],
  "title": "ListingCreate"
}
```

### `ListingImageResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "image_url": {
      "type": "string",
      "title": "Image Url"
    }
  },
  "type": "object",
  "required": [
    "id",
    "image_url"
  ],
  "title": "ListingImageResponse"
}
```

### `ListingPageResponse`

```json
{
  "properties": {
    "items": {
      "items": {
        "$ref": "#/components/schemas/ListingSummary"
      },
      "type": "array",
      "title": "Items"
    },
    "total": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Total"
    },
    "limit": {
      "type": "integer",
      "maximum": 100.0,
      "minimum": 1.0,
      "title": "Limit"
    },
    "offset": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Offset"
    }
  },
  "type": "object",
  "required": [
    "items",
    "total",
    "limit",
    "offset"
  ],
  "title": "ListingPageResponse"
}
```

### `ListingPreferenceCreate`

```json
{
  "properties": {
    "category_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Category Id"
    },
    "subcategory_id": {
      "anyOf": [
        {
          "type": "integer",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Subcategory Id"
    },
    "condition": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Condition"
    }
  },
  "type": "object",
  "required": [
    "category_id"
  ],
  "title": "ListingPreferenceCreate"
}
```

### `ListingPreferenceResponse`

```json
{
  "properties": {
    "category_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Category Id"
    },
    "subcategory_id": {
      "anyOf": [
        {
          "type": "integer",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Subcategory Id"
    },
    "condition": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Condition"
    },
    "id": {
      "type": "integer",
      "title": "Id"
    }
  },
  "type": "object",
  "required": [
    "category_id",
    "id"
  ],
  "title": "ListingPreferenceResponse"
}
```

### `ListingPreferencesUpdate`

```json
{
  "properties": {
    "preferences": {
      "items": {
        "$ref": "#/components/schemas/ListingPreferenceCreate"
      },
      "type": "array",
      "title": "Preferences"
    }
  },
  "type": "object",
  "required": [
    "preferences"
  ],
  "title": "ListingPreferencesUpdate"
}
```

### `ListingResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "owner_id": {
      "type": "integer",
      "title": "Owner Id"
    },
    "category_id": {
      "type": "integer",
      "title": "Category Id"
    },
    "subcategory_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Subcategory Id"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "estimated_value": {
      "type": "string",
      "title": "Estimated Value"
    },
    "city": {
      "type": "string",
      "title": "City"
    },
    "condition": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Condition"
    },
    "status": {
      "type": "string",
      "enum": [
        "available",
        "reserved",
        "paused",
        "traded"
      ],
      "title": "Status"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    },
    "images": {
      "items": {
        "$ref": "#/components/schemas/ListingImageResponse"
      },
      "type": "array",
      "title": "Images"
    },
    "description": {
      "type": "string",
      "title": "Description"
    },
    "preferences": {
      "items": {
        "$ref": "#/components/schemas/ListingPreferenceResponse"
      },
      "type": "array",
      "title": "Preferences"
    },
    "product": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/ProductDetailResponse"
        },
        {
          "type": "null"
        }
      ]
    },
    "vehicle": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/VehicleDetailResponse"
        },
        {
          "type": "null"
        }
      ]
    },
    "property_detail": {
      "anyOf": [
        {
          "$ref": "#/components/schemas/PropertyDetailResponse"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "type": "object",
  "required": [
    "id",
    "owner_id",
    "category_id",
    "subcategory_id",
    "title",
    "estimated_value",
    "city",
    "condition",
    "status",
    "created_at",
    "description"
  ],
  "title": "ListingResponse"
}
```

### `ListingStatusUpdate`

```json
{
  "properties": {
    "status": {
      "type": "string",
      "enum": [
        "available",
        "paused"
      ],
      "title": "Status"
    }
  },
  "type": "object",
  "required": [
    "status"
  ],
  "title": "ListingStatusUpdate"
}
```

### `ListingSummary`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "owner_id": {
      "type": "integer",
      "title": "Owner Id"
    },
    "category_id": {
      "type": "integer",
      "title": "Category Id"
    },
    "subcategory_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Subcategory Id"
    },
    "title": {
      "type": "string",
      "title": "Title"
    },
    "estimated_value": {
      "type": "string",
      "title": "Estimated Value"
    },
    "city": {
      "type": "string",
      "title": "City"
    },
    "condition": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Condition"
    },
    "status": {
      "type": "string",
      "enum": [
        "available",
        "reserved",
        "paused",
        "traded"
      ],
      "title": "Status"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    },
    "images": {
      "items": {
        "$ref": "#/components/schemas/ListingImageResponse"
      },
      "type": "array",
      "title": "Images"
    }
  },
  "type": "object",
  "required": [
    "id",
    "owner_id",
    "category_id",
    "subcategory_id",
    "title",
    "estimated_value",
    "city",
    "condition",
    "status",
    "created_at"
  ],
  "title": "ListingSummary"
}
```

### `ListingUpdate`

```json
{
  "properties": {
    "title": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 150,
          "minLength": 3
        },
        {
          "type": "null"
        }
      ],
      "title": "Title"
    },
    "description": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 10000,
          "minLength": 10
        },
        {
          "type": "null"
        }
      ],
      "title": "Description"
    },
    "estimated_value": {
      "anyOf": [
        {
          "type": "number",
          "minimum": 0.0
        },
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Estimated Value"
    },
    "city": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100,
          "minLength": 1
        },
        {
          "type": "null"
        }
      ],
      "title": "City"
    },
    "condition": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Condition"
    }
  },
  "type": "object",
  "title": "ListingUpdate"
}
```

### `MatchResponse`

```json
{
  "properties": {
    "listing": {
      "$ref": "#/components/schemas/ListingSummary"
    },
    "score": {
      "type": "integer",
      "maximum": 100.0,
      "minimum": 0.0,
      "title": "Score"
    },
    "reasons": {
      "items": {
        "type": "string"
      },
      "type": "array",
      "title": "Reasons"
    },
    "value_difference": {
      "type": "string",
      "title": "Value Difference"
    }
  },
  "type": "object",
  "required": [
    "listing",
    "score",
    "reasons",
    "value_difference"
  ],
  "title": "MatchResponse"
}
```

### `MessageCreate`

```json
{
  "properties": {
    "body": {
      "type": "string",
      "maxLength": 2000,
      "minLength": 1,
      "title": "Body"
    },
    "client_id": {
      "type": "string",
      "format": "uuid",
      "title": "Client Id"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "body",
    "client_id"
  ],
  "title": "MessageCreate"
}
```

### `MessageRead`

```json
{
  "properties": {
    "through_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Through Id"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "through_id"
  ],
  "title": "MessageRead"
}
```

### `MessageResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "trade_id": {
      "type": "integer",
      "title": "Trade Id"
    },
    "sender_id": {
      "type": "integer",
      "title": "Sender Id"
    },
    "body": {
      "type": "string",
      "title": "Body"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    },
    "read_at": {
      "anyOf": [
        {
          "type": "string",
          "format": "date-time"
        },
        {
          "type": "null"
        }
      ],
      "title": "Read At"
    }
  },
  "type": "object",
  "required": [
    "id",
    "trade_id",
    "sender_id",
    "body",
    "created_at",
    "read_at"
  ],
  "title": "MessageResponse"
}
```

### `NotificationResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "trade_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Trade Id"
    },
    "event_type": {
      "type": "string",
      "title": "Event Type"
    },
    "message": {
      "type": "string",
      "title": "Message"
    },
    "is_read": {
      "type": "boolean",
      "title": "Is Read"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    }
  },
  "type": "object",
  "required": [
    "id",
    "trade_id",
    "event_type",
    "message",
    "is_read",
    "created_at"
  ],
  "title": "NotificationResponse"
}
```

### `PasswordReset`

```json
{
  "properties": {
    "token": {
      "type": "string",
      "maxLength": 43,
      "minLength": 43,
      "pattern": "^[A-Za-z0-9_-]+$",
      "title": "Token"
    },
    "new_password": {
      "type": "string",
      "maxLength": 128,
      "minLength": 8,
      "title": "New Password"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "token",
    "new_password"
  ],
  "title": "PasswordReset"
}
```

### `PasswordResetEmail`

```json
{
  "properties": {
    "language": {
      "type": "string",
      "enum": [
        "en",
        "ru",
        "tg"
      ],
      "title": "Language",
      "default": "ru"
    },
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "email"
  ],
  "title": "PasswordResetEmail"
}
```

### `ProductDetailCreate`

```json
{
  "properties": {
    "brand": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Brand"
    },
    "model": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Model"
    }
  },
  "type": "object",
  "title": "ProductDetailCreate"
}
```

### `ProductDetailResponse`

```json
{
  "properties": {
    "brand": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Brand"
    },
    "model": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Model"
    },
    "listing_id": {
      "type": "integer",
      "title": "Listing Id"
    }
  },
  "type": "object",
  "required": [
    "listing_id"
  ],
  "title": "ProductDetailResponse"
}
```

### `ProductDetailUpdate`

```json
{
  "properties": {
    "brand": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Brand"
    },
    "model": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Model"
    }
  },
  "type": "object",
  "title": "ProductDetailUpdate"
}
```

### `PropertyDetailCreate`

```json
{
  "properties": {
    "area": {
      "anyOf": [
        {
          "type": "number",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "string"
        }
      ],
      "title": "Area"
    },
    "rooms": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Rooms"
    },
    "bathrooms": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Bathrooms"
    },
    "floor": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Floor"
    },
    "total_floors": {
      "anyOf": [
        {
          "type": "integer",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Total Floors"
    },
    "renovation": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Renovation"
    }
  },
  "type": "object",
  "required": [
    "area"
  ],
  "title": "PropertyDetailCreate"
}
```

### `PropertyDetailResponse`

```json
{
  "properties": {
    "area": {
      "type": "string",
      "title": "Area"
    },
    "rooms": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Rooms"
    },
    "bathrooms": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Bathrooms"
    },
    "floor": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Floor"
    },
    "total_floors": {
      "anyOf": [
        {
          "type": "integer",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Total Floors"
    },
    "renovation": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Renovation"
    },
    "listing_id": {
      "type": "integer",
      "title": "Listing Id"
    }
  },
  "type": "object",
  "required": [
    "area",
    "listing_id"
  ],
  "title": "PropertyDetailResponse"
}
```

### `PropertyDetailUpdate`

```json
{
  "properties": {
    "area": {
      "anyOf": [
        {
          "type": "number",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Area"
    },
    "rooms": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Rooms"
    },
    "bathrooms": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Bathrooms"
    },
    "floor": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Floor"
    },
    "total_floors": {
      "anyOf": [
        {
          "type": "integer",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Total Floors"
    },
    "renovation": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Renovation"
    }
  },
  "type": "object",
  "title": "PropertyDetailUpdate"
}
```

### `ReportCreate`

```json
{
  "properties": {
    "reason": {
      "type": "string",
      "maxLength": 2000,
      "minLength": 10,
      "title": "Reason"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "reason"
  ],
  "title": "ReportCreate"
}
```

### `ReportDecision`

```json
{
  "properties": {
    "status": {
      "type": "string",
      "enum": [
        "resolved",
        "dismissed"
      ],
      "title": "Status"
    },
    "response": {
      "type": "string",
      "maxLength": 2000,
      "minLength": 5,
      "title": "Response"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "status",
    "response"
  ],
  "title": "ReportDecision"
}
```

### `ReportResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "listing_id": {
      "anyOf": [
        {
          "type": "integer"
        },
        {
          "type": "null"
        }
      ],
      "title": "Listing Id"
    },
    "listing_title": {
      "type": "string",
      "title": "Listing Title"
    },
    "reason": {
      "type": "string",
      "title": "Reason"
    },
    "status": {
      "type": "string",
      "title": "Status"
    },
    "response": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Response"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    },
    "reviewed_at": {
      "anyOf": [
        {
          "type": "string",
          "format": "date-time"
        },
        {
          "type": "null"
        }
      ],
      "title": "Reviewed At"
    }
  },
  "type": "object",
  "required": [
    "id",
    "listing_id",
    "listing_title",
    "reason",
    "status",
    "response",
    "created_at",
    "reviewed_at"
  ],
  "title": "ReportResponse"
}
```

### `ReviewCreate`

```json
{
  "properties": {
    "rating": {
      "type": "integer",
      "maximum": 5.0,
      "minimum": 1.0,
      "title": "Rating"
    },
    "comment": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 2000
        },
        {
          "type": "null"
        }
      ],
      "title": "Comment"
    }
  },
  "additionalProperties": false,
  "type": "object",
  "required": [
    "rating"
  ],
  "title": "ReviewCreate"
}
```

### `ReviewPage`

```json
{
  "properties": {
    "items": {
      "items": {
        "$ref": "#/components/schemas/ReviewResponse"
      },
      "type": "array",
      "title": "Items"
    },
    "total": {
      "type": "integer",
      "title": "Total"
    },
    "average_rating": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "null"
        }
      ],
      "title": "Average Rating"
    },
    "limit": {
      "type": "integer",
      "title": "Limit"
    },
    "offset": {
      "type": "integer",
      "title": "Offset"
    }
  },
  "type": "object",
  "required": [
    "items",
    "total",
    "average_rating",
    "limit",
    "offset"
  ],
  "title": "ReviewPage"
}
```

### `ReviewResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "author": {
      "$ref": "#/components/schemas/UserPublicResponse"
    },
    "recipient_id": {
      "type": "integer",
      "title": "Recipient Id"
    },
    "rating": {
      "type": "integer",
      "title": "Rating"
    },
    "comment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Comment"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    }
  },
  "type": "object",
  "required": [
    "id",
    "author",
    "recipient_id",
    "rating",
    "comment",
    "created_at"
  ],
  "title": "ReviewResponse"
}
```

### `SubcategoryCreate`

```json
{
  "properties": {
    "category_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Category Id"
    },
    "name": {
      "type": "string",
      "maxLength": 100,
      "minLength": 1,
      "title": "Name"
    }
  },
  "type": "object",
  "required": [
    "category_id",
    "name"
  ],
  "title": "SubcategoryCreate"
}
```

### `SubcategoryResponse`

```json
{
  "properties": {
    "category_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Category Id"
    },
    "name": {
      "type": "string",
      "maxLength": 100,
      "minLength": 1,
      "title": "Name"
    },
    "id": {
      "type": "integer",
      "title": "Id"
    }
  },
  "type": "object",
  "required": [
    "category_id",
    "name",
    "id"
  ],
  "title": "SubcategoryResponse"
}
```

### `SubcategoryUpdate`

```json
{
  "properties": {
    "name": {
      "type": "string",
      "maxLength": 100,
      "minLength": 1,
      "title": "Name"
    }
  },
  "type": "object",
  "required": [
    "name"
  ],
  "title": "SubcategoryUpdate"
}
```

### `Token`

```json
{
  "properties": {
    "access_token": {
      "type": "string",
      "title": "Access Token"
    },
    "token_type": {
      "type": "string",
      "title": "Token Type",
      "default": "bearer"
    }
  },
  "type": "object",
  "required": [
    "access_token"
  ],
  "title": "Token"
}
```

### `TradeCreate`

```json
{
  "properties": {
    "offered_listing_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Offered Listing Id"
    },
    "requested_listing_id": {
      "type": "integer",
      "exclusiveMinimum": 0.0,
      "title": "Requested Listing Id"
    },
    "comment": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 2000
        },
        {
          "type": "null"
        }
      ],
      "title": "Comment"
    }
  },
  "type": "object",
  "required": [
    "offered_listing_id",
    "requested_listing_id"
  ],
  "title": "TradeCreate"
}
```

### `TradeResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "sender_id": {
      "type": "integer",
      "title": "Sender Id"
    },
    "receiver_id": {
      "type": "integer",
      "title": "Receiver Id"
    },
    "offered_listing_id": {
      "type": "integer",
      "title": "Offered Listing Id"
    },
    "requested_listing_id": {
      "type": "integer",
      "title": "Requested Listing Id"
    },
    "comment": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Comment"
    },
    "status": {
      "type": "string",
      "enum": [
        "pending",
        "accepted",
        "rejected",
        "cancelled",
        "completed"
      ],
      "title": "Status"
    },
    "sender_confirmed": {
      "type": "boolean",
      "title": "Sender Confirmed"
    },
    "receiver_confirmed": {
      "type": "boolean",
      "title": "Receiver Confirmed"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    },
    "completed_at": {
      "anyOf": [
        {
          "type": "string",
          "format": "date-time"
        },
        {
          "type": "null"
        }
      ],
      "title": "Completed At"
    }
  },
  "type": "object",
  "required": [
    "id",
    "sender_id",
    "receiver_id",
    "offered_listing_id",
    "requested_listing_id",
    "comment",
    "status",
    "sender_confirmed",
    "receiver_confirmed",
    "created_at",
    "completed_at"
  ],
  "title": "TradeResponse"
}
```

### `UnreadCountResponse`

```json
{
  "properties": {
    "unread_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Unread Count"
    }
  },
  "type": "object",
  "required": [
    "unread_count"
  ],
  "title": "UnreadCountResponse"
}
```

### `UnreadMessages`

```json
{
  "properties": {
    "total": {
      "type": "integer",
      "title": "Total"
    },
    "trades": {
      "additionalProperties": {
        "type": "integer"
      },
      "type": "object",
      "title": "Trades"
    }
  },
  "type": "object",
  "required": [
    "total",
    "trades"
  ],
  "title": "UnreadMessages"
}
```

### `UserCreate`

```json
{
  "properties": {
    "username": {
      "type": "string",
      "maxLength": 50,
      "minLength": 3,
      "title": "Username"
    },
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    },
    "password": {
      "type": "string",
      "maxLength": 128,
      "minLength": 8,
      "title": "Password"
    }
  },
  "type": "object",
  "required": [
    "username",
    "email",
    "password"
  ],
  "title": "UserCreate"
}
```

### `UserProfileResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "username": {
      "type": "string",
      "title": "Username"
    },
    "avatar_url": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Avatar Url"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    },
    "active_listing_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Active Listing Count"
    },
    "completed_trade_count": {
      "type": "integer",
      "minimum": 0.0,
      "title": "Completed Trade Count"
    }
  },
  "type": "object",
  "required": [
    "id",
    "username",
    "avatar_url",
    "created_at",
    "active_listing_count",
    "completed_trade_count"
  ],
  "title": "UserProfileResponse"
}
```

### `UserPublicResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "username": {
      "type": "string",
      "title": "Username"
    },
    "avatar_url": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Avatar Url"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    }
  },
  "type": "object",
  "required": [
    "id",
    "username",
    "avatar_url",
    "created_at"
  ],
  "title": "UserPublicResponse"
}
```

### `UserResponse`

```json
{
  "properties": {
    "id": {
      "type": "integer",
      "title": "Id"
    },
    "username": {
      "type": "string",
      "title": "Username"
    },
    "avatar_url": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Avatar Url"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "title": "Created At"
    },
    "email": {
      "type": "string",
      "format": "email",
      "title": "Email"
    },
    "role": {
      "type": "string",
      "enum": [
        "user",
        "admin"
      ],
      "title": "Role"
    },
    "is_active": {
      "type": "boolean",
      "title": "Is Active"
    },
    "is_email_verified": {
      "type": "boolean",
      "title": "Is Email Verified"
    }
  },
  "type": "object",
  "required": [
    "id",
    "username",
    "avatar_url",
    "created_at",
    "email",
    "role",
    "is_active",
    "is_email_verified"
  ],
  "title": "UserResponse"
}
```

### `UserStatusUpdate`

```json
{
  "properties": {
    "is_active": {
      "type": "boolean",
      "title": "Is Active"
    }
  },
  "type": "object",
  "required": [
    "is_active"
  ],
  "title": "UserStatusUpdate"
}
```

### `UserUpdate`

```json
{
  "properties": {
    "username": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50,
          "minLength": 3
        },
        {
          "type": "null"
        }
      ],
      "title": "Username"
    },
    "email": {
      "anyOf": [
        {
          "type": "string",
          "format": "email"
        },
        {
          "type": "null"
        }
      ],
      "title": "Email"
    }
  },
  "type": "object",
  "title": "UserUpdate"
}
```

### `ValidationError`

```json
{
  "properties": {
    "loc": {
      "items": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "integer"
          }
        ]
      },
      "type": "array",
      "title": "Location"
    },
    "msg": {
      "type": "string",
      "title": "Message"
    },
    "type": {
      "type": "string",
      "title": "Error Type"
    },
    "input": {
      "title": "Input"
    },
    "ctx": {
      "type": "object",
      "title": "Context"
    }
  },
  "type": "object",
  "required": [
    "loc",
    "msg",
    "type"
  ],
  "title": "ValidationError"
}
```

### `VehicleDetailCreate`

```json
{
  "properties": {
    "brand": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Brand"
    },
    "model": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Model"
    },
    "year": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 1800.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Year"
    },
    "mileage": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Mileage"
    },
    "color": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Color"
    },
    "fuel_type": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Fuel Type"
    },
    "transmission": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Transmission"
    },
    "engine_volume": {
      "anyOf": [
        {
          "type": "number",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Engine Volume"
    }
  },
  "type": "object",
  "title": "VehicleDetailCreate"
}
```

### `VehicleDetailResponse`

```json
{
  "properties": {
    "brand": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Brand"
    },
    "model": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Model"
    },
    "year": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 1800.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Year"
    },
    "mileage": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Mileage"
    },
    "color": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Color"
    },
    "fuel_type": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Fuel Type"
    },
    "transmission": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Transmission"
    },
    "engine_volume": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Engine Volume"
    },
    "listing_id": {
      "type": "integer",
      "title": "Listing Id"
    }
  },
  "type": "object",
  "required": [
    "listing_id"
  ],
  "title": "VehicleDetailResponse"
}
```

### `VehicleDetailUpdate`

```json
{
  "properties": {
    "brand": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Brand"
    },
    "model": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 100
        },
        {
          "type": "null"
        }
      ],
      "title": "Model"
    },
    "year": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 1800.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Year"
    },
    "mileage": {
      "anyOf": [
        {
          "type": "integer",
          "minimum": 0.0
        },
        {
          "type": "null"
        }
      ],
      "title": "Mileage"
    },
    "color": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Color"
    },
    "fuel_type": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Fuel Type"
    },
    "transmission": {
      "anyOf": [
        {
          "type": "string",
          "maxLength": 50
        },
        {
          "type": "null"
        }
      ],
      "title": "Transmission"
    },
    "engine_volume": {
      "anyOf": [
        {
          "type": "number",
          "exclusiveMinimum": 0.0
        },
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "title": "Engine Volume"
    }
  },
  "type": "object",
  "title": "VehicleDetailUpdate"
}
```

## Системные маршруты

`GET /` — index.html; `/static/{path}` — статические ресурсы; `/media/{path}` — публичные файлы; `/docs`, `/redoc`, `/openapi.json` — документация. Они не являются приватными API. Версия пути /api/v1 отсутствует.
