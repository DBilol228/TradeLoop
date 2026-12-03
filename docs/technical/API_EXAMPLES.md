# Примеры всех API-операций

[Полный контракт](API.md) · [Главный документ](../../PROJECT_TECHNICAL_DOCUMENTATION_RU.md#s11)

Это синтетические схемные примеры, не реальные запросы/пользователи/токены. IDs замените существующими записями с нужными правами и состояниями. Межтабличные условия, exactly-one details, сроки и state machine нужно сверять с бизнес-логикой; примеры не являются готовым seed или гарантированно исполнимыми командами. Никакие примеры не отправлялись серверу.

## POST `/auth/register`

```http
POST /auth/register
Content-Type: application/json

{
  "username": "demo_user",
  "email": "demo@example.com",
  "password": "example-password"
}
```

Успешный ответ: **201**.

```json
{
  "id": 1,
  "username": "demo_user",
  "avatar_url": "Пример",
  "created_at": "2026-12-01T10:00:00Z",
  "email": "demo@example.com",
  "role": "user",
  "is_active": true,
  "is_email_verified": true
}
```

## POST `/auth/login`

```http
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=demo_user&password=example-password
```

Успешный ответ: **200**.

```json
{
  "access_token": "<JWT из login>"
}
```

## GET `/auth/me`

```http
GET /auth/me
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "username": "demo_user",
  "avatar_url": "Пример",
  "created_at": "2026-12-01T10:00:00Z",
  "email": "demo@example.com",
  "role": "user",
  "is_active": true,
  "is_email_verified": true
}
```

## GET `/categories`

```http
GET /categories
```

Успешный ответ: **200**.

```json
[]
```

## POST `/categories`

```http
POST /categories
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "name": "Пример",
  "slug": "products"
}
```

Успешный ответ: **201**.

```json
{
  "name": "Пример",
  "slug": "products",
  "id": 1
}
```

## GET `/subcategories`

```http
GET /subcategories
```

Успешный ответ: **200**.

```json
[]
```

## POST `/subcategories`

```http
POST /subcategories
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "category_id": 1,
  "name": "Пример"
}
```

Успешный ответ: **201**.

```json
{
  "category_id": 1,
  "name": "Пример",
  "id": 1
}
```

## PATCH `/categories/{category_id}`

```http
PATCH /categories/1
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "name": "Пример"
}
```

Успешный ответ: **200**.

```json
{
  "name": "Пример",
  "slug": "products",
  "id": 1
}
```

## DELETE `/categories/{category_id}`

```http
DELETE /categories/1
Authorization: Bearer <JWT из login>
```

Успешный ответ: **204**.
Тело отсутствует.

## PATCH `/subcategories/{subcategory_id}`

```http
PATCH /subcategories/1
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "name": "Пример"
}
```

Успешный ответ: **200**.

```json
{
  "category_id": 1,
  "name": "Пример",
  "id": 1
}
```

## DELETE `/subcategories/{subcategory_id}`

```http
DELETE /subcategories/1
Authorization: Bearer <JWT из login>
```

Успешный ответ: **204**.
Тело отсутствует.

## POST `/listings`

```http
POST /listings
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "title": "Пример",
  "description": "Исправная вещь, есть следы использования.",
  "category_id": 1,
  "estimated_value": 1,
  "city": "Душанбе",
  "product": {
    "brand": "Example",
    "model": "Camera"
  }
}
```

Успешный ответ: **201**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## GET `/listings`

```http
GET /listings
```

Успешный ответ: **200**.

```json
{
  "items": [],
  "total": 1,
  "limit": 1.0,
  "offset": 1
}
```

## GET `/listings/mine`

```http
GET /listings/mine
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "items": [],
  "total": 1,
  "limit": 1.0,
  "offset": 1
}
```

## PATCH `/listings/{listing_id}/product`

```http
PATCH /listings/1/product
Authorization: Bearer <JWT из login>
Content-Type: application/json

{}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## PATCH `/listings/{listing_id}/vehicle`

```http
PATCH /listings/1/vehicle
Authorization: Bearer <JWT из login>
Content-Type: application/json

{}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## PATCH `/listings/{listing_id}/property`

```http
PATCH /listings/1/property
Authorization: Bearer <JWT из login>
Content-Type: application/json

{}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## PATCH `/listings/{listing_id}/preferences`

```http
PATCH /listings/1/preferences
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "preferences": []
}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## PATCH `/listings/{listing_id}/status`

```http
PATCH /listings/1/status
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "status": "available"
}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## GET `/listings/{listing_id}/similar`

```http
GET /listings/1/similar
```

Успешный ответ: **200**.

```json
[]
```

## GET `/listings/{listing_id}`

```http
GET /listings/1
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## PATCH `/listings/{listing_id}`

```http
PATCH /listings/1
Authorization: Bearer <JWT из login>
Content-Type: application/json

{}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## DELETE `/listings/{listing_id}`

```http
DELETE /listings/1
Authorization: Bearer <JWT из login>
```

Успешный ответ: **204**.
Тело отсутствует.

## POST `/listings/{listing_id}/images`

```http
POST /listings/1/images
Authorization: Bearer <JWT из login>
Content-Type: multipart/form-data

<multipart boundary; file/files: выбранный JPEG/PNG/WebP>
```

Успешный ответ: **201**.

```json
[]
```

## DELETE `/listings/{listing_id}/images/{image_id}`

```http
DELETE /listings/1/images/1
Authorization: Bearer <JWT из login>
```

Успешный ответ: **204**.
Тело отсутствует.

## GET `/users/me`

```http
GET /users/me
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "username": "demo_user",
  "avatar_url": "Пример",
  "created_at": "2026-12-01T10:00:00Z",
  "email": "demo@example.com",
  "role": "user",
  "is_active": true,
  "is_email_verified": true
}
```

## PATCH `/users/me`

```http
PATCH /users/me
Authorization: Bearer <JWT из login>
Content-Type: application/json

{}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "username": "demo_user",
  "avatar_url": "Пример",
  "created_at": "2026-12-01T10:00:00Z",
  "email": "demo@example.com",
  "role": "user",
  "is_active": true,
  "is_email_verified": true
}
```

## GET `/users/{user_id}/listings`

```http
GET /users/1/listings
```

Успешный ответ: **200**.

```json
{
  "items": [],
  "total": 1,
  "limit": 1.0,
  "offset": 1
}
```

## GET `/users/{user_id}`

```http
GET /users/1
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "username": "demo_user",
  "avatar_url": "Пример",
  "created_at": "2026-12-01T10:00:00Z",
  "active_listing_count": 1,
  "completed_trade_count": 1
}
```

## POST `/users/me/avatar`

```http
POST /users/me/avatar
Authorization: Bearer <JWT из login>
Content-Type: multipart/form-data

<multipart boundary; file/files: выбранный JPEG/PNG/WebP>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "username": "demo_user",
  "avatar_url": "Пример",
  "created_at": "2026-12-01T10:00:00Z",
  "email": "demo@example.com",
  "role": "user",
  "is_active": true,
  "is_email_verified": true
}
```

## DELETE `/users/me/avatar`

```http
DELETE /users/me/avatar
Authorization: Bearer <JWT из login>
```

Успешный ответ: **204**.
Тело отсутствует.

## POST `/favorites`

```http
POST /favorites
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "listing_id": 1
}
```

Успешный ответ: **201**.

```json
{
  "id": 1,
  "listing": {
    "id": 1,
    "owner_id": 1,
    "category_id": 1,
    "subcategory_id": 1,
    "title": "Пример",
    "estimated_value": "100.00",
    "city": "Душанбе",
    "condition": "Пример",
    "status": "available",
    "created_at": "2026-12-01T10:00:00Z"
  },
  "created_at": "2026-12-01T10:00:00Z"
}
```

## GET `/favorites`

```http
GET /favorites
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## DELETE `/favorites/{listing_id}`

```http
DELETE /favorites/1
Authorization: Bearer <JWT из login>
```

Успешный ответ: **204**.
Тело отсутствует.

## GET `/notifications`

```http
GET /notifications
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## GET `/notifications/unread-count`

```http
GET /notifications/unread-count
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "unread_count": 1
}
```

## PATCH `/notifications/read-all`

```http
PATCH /notifications/read-all
Authorization: Bearer <JWT из login>
```

Успешный ответ: **204**.
Тело отсутствует.

## PATCH `/notifications/{notification_id}/read`

```http
PATCH /notifications/1/read
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "trade_id": 1,
  "event_type": "Пример",
  "message": "Пример текста для демонстрации контракта.",
  "is_read": true,
  "created_at": "2026-12-01T10:00:00Z"
}
```

## POST `/trades`

```http
POST /trades
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "offered_listing_id": 1,
  "requested_listing_id": 2,
  "comment": "Пример текста для демонстрации контракта."
}
```

Успешный ответ: **201**.

```json
{
  "id": 1,
  "sender_id": 1,
  "receiver_id": 2,
  "offered_listing_id": 1,
  "requested_listing_id": 2,
  "comment": "Пример текста для демонстрации контракта.",
  "status": "pending",
  "sender_confirmed": true,
  "receiver_confirmed": true,
  "created_at": "2026-12-01T10:00:00Z",
  "completed_at": "2026-12-01T10:00:00Z"
}
```

## GET `/trades`

```http
GET /trades
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## GET `/trades/{trade_id}`

```http
GET /trades/1
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "sender_id": 1,
  "receiver_id": 2,
  "offered_listing_id": 1,
  "requested_listing_id": 2,
  "comment": "Пример текста для демонстрации контракта.",
  "status": "pending",
  "sender_confirmed": true,
  "receiver_confirmed": true,
  "created_at": "2026-12-01T10:00:00Z",
  "completed_at": "2026-12-01T10:00:00Z"
}
```

## GET `/trades/compare/{first_listing_id}/{second_listing_id}`

```http
GET /trades/compare/1/1
```

Успешный ответ: **200**.

```json
{
  "offered_value": "Пример",
  "requested_value": "Пример",
  "value_difference": "Пример",
  "percentage_difference": "Пример",
  "closeness_score": 1
}
```

## PATCH `/trades/{trade_id}/accept`

```http
PATCH /trades/1/accept
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "sender_id": 1,
  "receiver_id": 2,
  "offered_listing_id": 1,
  "requested_listing_id": 2,
  "comment": "Пример текста для демонстрации контракта.",
  "status": "pending",
  "sender_confirmed": true,
  "receiver_confirmed": true,
  "created_at": "2026-12-01T10:00:00Z",
  "completed_at": "2026-12-01T10:00:00Z"
}
```

## PATCH `/trades/{trade_id}/reject`

```http
PATCH /trades/1/reject
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "sender_id": 1,
  "receiver_id": 2,
  "offered_listing_id": 1,
  "requested_listing_id": 2,
  "comment": "Пример текста для демонстрации контракта.",
  "status": "pending",
  "sender_confirmed": true,
  "receiver_confirmed": true,
  "created_at": "2026-12-01T10:00:00Z",
  "completed_at": "2026-12-01T10:00:00Z"
}
```

## PATCH `/trades/{trade_id}/cancel`

```http
PATCH /trades/1/cancel
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "sender_id": 1,
  "receiver_id": 2,
  "offered_listing_id": 1,
  "requested_listing_id": 2,
  "comment": "Пример текста для демонстрации контракта.",
  "status": "pending",
  "sender_confirmed": true,
  "receiver_confirmed": true,
  "created_at": "2026-12-01T10:00:00Z",
  "completed_at": "2026-12-01T10:00:00Z"
}
```

## PATCH `/trades/{trade_id}/confirm`

```http
PATCH /trades/1/confirm
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "sender_id": 1,
  "receiver_id": 2,
  "offered_listing_id": 1,
  "requested_listing_id": 2,
  "comment": "Пример текста для демонстрации контракта.",
  "status": "pending",
  "sender_confirmed": true,
  "receiver_confirmed": true,
  "created_at": "2026-12-01T10:00:00Z",
  "completed_at": "2026-12-01T10:00:00Z"
}
```

## GET `/matches/{listing_id}`

```http
GET /matches/1
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## GET `/admin/users`

```http
GET /admin/users
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## PATCH `/admin/users/{user_id}/status`

```http
PATCH /admin/users/1/status
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "is_active": true
}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "username": "demo_user",
  "avatar_url": "Пример",
  "created_at": "2026-12-01T10:00:00Z",
  "email": "demo@example.com",
  "role": "user",
  "is_active": true,
  "is_email_verified": true
}
```

## GET `/admin/listings`

```http
GET /admin/listings
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "items": [],
  "total": 1,
  "limit": 1.0,
  "offset": 1
}
```

## PATCH `/admin/listings/{listing_id}/status`

```http
PATCH /admin/listings/1/status
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "status": "available"
}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "owner_id": 1,
  "category_id": 1,
  "subcategory_id": 1,
  "title": "Пример",
  "estimated_value": "100.00",
  "city": "Душанбе",
  "condition": "Пример",
  "status": "available",
  "created_at": "2026-12-01T10:00:00Z",
  "description": "Исправная вещь, есть следы использования."
}
```

## GET `/admin/trades`

```http
GET /admin/trades
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## GET `/admin/statistics`

```http
GET /admin/statistics
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "users_count": 1,
  "listings_count": 1,
  "products_count": 1,
  "vehicles_count": 1,
  "properties_count": 1,
  "active_trades_count": 1,
  "completed_trades_count": 1
}
```

## GET `/products`

```http
GET /products
```

Успешный ответ: **200**.

```json
{
  "items": [],
  "total": 1,
  "limit": 1.0,
  "offset": 1
}
```

## GET `/vehicles`

```http
GET /vehicles
```

Успешный ответ: **200**.

```json
{
  "items": [],
  "total": 1,
  "limit": 1.0,
  "offset": 1
}
```

## GET `/properties`

```http
GET /properties
```

Успешный ответ: **200**.

```json
{
  "items": [],
  "total": 1,
  "limit": 1.0,
  "offset": 1
}
```

## GET `/assistant/status`

```http
GET /assistant/status
```

Успешный ответ: **200**.

```json
{
  "configured": true
}
```

## POST `/assistant/chat`

```http
POST /assistant/chat
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "message": "Пример текста для демонстрации контракта.",
  "language": "ru"
}
```

Успешный ответ: **200**.

```json
{
  "answer": "Пример"
}
```

## POST `/auth/forgot-password`

```http
POST /auth/forgot-password
Content-Type: application/json

{
  "language": "ru",
  "email": "demo@example.com"
}
```

Успешный ответ: **200**.

```json
{
  "message": "Пример текста для демонстрации контракта."
}
```

## POST `/auth/reset-password`

```http
POST /auth/reset-password
Content-Type: application/json

{
  "token": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
  "new_password": "example-password"
}
```

Успешный ответ: **200**.

```json
{
  "message": "Пример текста для демонстрации контракта."
}
```

## POST `/auth/request-email-verification`

```http
POST /auth/request-email-verification
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "language": "ru"
}
```

Успешный ответ: **200**.

```json
{
  "message": "Пример текста для демонстрации контракта."
}
```

## POST `/auth/verify-email`

```http
POST /auth/verify-email
Content-Type: application/json

{
  "token": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
}
```

Успешный ответ: **200**.

```json
{
  "message": "Пример текста для демонстрации контракта."
}
```

## GET `/chat/unread`

```http
GET /chat/unread
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
{
  "total": 1,
  "trades": {}
}
```

## GET `/trades/{trade_id}/messages`

```http
GET /trades/1/messages
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## POST `/trades/{trade_id}/messages`

```http
POST /trades/1/messages
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "body": "Пример текста для демонстрации контракта.",
  "client_id": "123e4567-e89b-42d3-a456-426614174000"
}
```

Успешный ответ: **201**.

```json
{
  "id": 1,
  "trade_id": 1,
  "sender_id": 1,
  "body": "Пример текста для демонстрации контракта.",
  "created_at": "2026-12-01T10:00:00Z",
  "read_at": "2026-12-01T10:00:00Z"
}
```

## POST `/trades/{trade_id}/messages/read`

```http
POST /trades/1/messages/read
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "through_id": 1
}
```

Успешный ответ: **204**.
Тело отсутствует.

## POST `/trades/{trade_id}/reviews`

```http
POST /trades/1/reviews
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "rating": 1.0,
  "comment": "Пример текста для демонстрации контракта."
}
```

Успешный ответ: **201**.

```json
{
  "id": 1,
  "author": {
    "id": 1,
    "username": "demo_user",
    "avatar_url": "Пример",
    "created_at": "2026-12-01T10:00:00Z"
  },
  "recipient_id": 2,
  "rating": 1,
  "comment": "Пример текста для демонстрации контракта.",
  "created_at": "2026-12-01T10:00:00Z"
}
```

## GET `/trades/{trade_id}/reviews`

```http
GET /trades/1/reviews
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## GET `/users/{user_id}/reviews`

```http
GET /users/1/reviews
```

Успешный ответ: **200**.

```json
{
  "items": [],
  "total": 1,
  "average_rating": 1,
  "limit": 1,
  "offset": 1
}
```

## POST `/listings/{listing_id}/reports`

```http
POST /listings/1/reports
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "reason": "Пример текста для демонстрации контракта."
}
```

Успешный ответ: **201**.

```json
{
  "id": 1,
  "listing_id": 1,
  "listing_title": "Пример",
  "reason": "Пример текста для демонстрации контракта.",
  "status": "Пример",
  "response": "Пример текста для демонстрации контракта.",
  "created_at": "2026-12-01T10:00:00Z",
  "reviewed_at": "2026-12-01T10:00:00Z"
}
```

## GET `/reports/mine`

```http
GET /reports/mine
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## GET `/admin/reports`

```http
GET /admin/reports
Authorization: Bearer <JWT из login>
```

Успешный ответ: **200**.

```json
[]
```

## PATCH `/admin/reports/{report_id}`

```http
PATCH /admin/reports/1
Authorization: Bearer <JWT из login>
Content-Type: application/json

{
  "status": "resolved",
  "response": "Пример текста для демонстрации контракта."
}
```

Успешный ответ: **200**.

```json
{
  "id": 1,
  "listing_id": 1,
  "listing_title": "Пример",
  "reason": "Пример текста для демонстрации контракта.",
  "status": "Пример",
  "response": "Пример текста для демонстрации контракта.",
  "created_at": "2026-12-01T10:00:00Z",
  "reviewed_at": "2026-12-01T10:00:00Z"
}
```
