# Споры по обменам

Это дополнение после технического аудита с ревизией 55409bfb527f. Добавлена ревизия 05d0ac6c9d71 и таблица disputes. Основной аудит остаётся историческим срезом до внедрения этой функции.

Участник может открыть один спор на принятый или завершённый обмен, указав причину 10–2000 символов. Оба участника видят текст и решение; посторонние не имеют доступа. Администратор видит список споров, но не получает доступ к частной переписке. Администратор-участник не может решать собственный спор.

Открытый спор блокирует подтверждение обмена. Принятые вещи остаются зарезервированными. Решения resolved/dismissed закрывают спор с обязательным ответом 10–2000 символов, не изменяя сам обмен. После этого принятый обмен можно подтвердить. Решение cancelled разрешено только для accepted: обмен отменяется, обе reserved вещи переходят в paused с is_admin_paused=True. Только администратор может затем вернуть их в каталог. Completed не переводится обратно и физическая передача автоматически не отменяется. Повторного открытия/изменения решения нет; вложения и обсуждение доказательств пока не поддерживаются.

Уведомления dispute_opened/dispute_reviewed создаются обоим участникам в транзакции. Lock order: trade → dispute/listings; confirm тоже сначала блокирует trade. Это сериализует открытие спора, подтверждение и решение.

| Метод | URL | Доступ | Результат |
|---|---|---|---|
| POST | /trades/{trade_id}/dispute | Участник | 201; reason в JSON; 409 при неподходящем состоянии/повторе |
| GET | /trades/{trade_id}/dispute | Участник | Объект или null; 404 постороннему |
| GET | /admin/disputes | Администратор | Массив; status, limit 1–100, offset ≥0 |
| PATCH | /admin/disputes/{dispute_id} | Независимый администратор | status resolved/dismissed/cancelled + response; 409 при закрытом споре/попытке отменить completed |

Таблица disputes: id PK; trade_id FK trades.id UNIQUE; opened_by FK users.id; reason Text; status String(20) CHECK open/resolved/dismissed/cancelled, ORM default open, index; response nullable Text; reviewed_by nullable FK users.id; created_at timestamptz server now(); reviewed_at nullable timestamptz. Отдельного статуса disputed в trades нет, активность спора проверяется по связанной таблице.

Код: app/models/dispute.py, app/schemas/dispute.py, app/routers/disputes.py, app/static/disputes.js; проверка confirm — app/services/trading.py. Миграция: app/database/migrations/versions/05d0ac6c9d71_add_exchange_disputes.py.

Проверки: backend tests — права, pending/accepted/completed, дубликат, блокировка confirm, уведомления, отмена с admin pause, запрет самостоятельного решения админом. tests/check_disputes_frontend.py — mock browser workflow. Это не нагрузочный тест и не судебное разрешение спора.