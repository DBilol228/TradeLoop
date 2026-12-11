# TradeLoop

Latest reliability fixes: [visibility, atomic editor saves and authentication limits](docs/technical/FIXES_2026-12-03.md). New features: [AI search, MultiSwap, photo drafts and AI expense tracking](docs/technical/AI_MULTISWAP_RU.md).

Reliability update (2026-12-10): [isolated AI accounting, search caching, MultiSwap pagination and shared request limits](docs/technical/RELIABILITY_2026-12-10_RU.md).

TradeLoop is a learning project for exchanging goods, vehicles, and properties. Users publish listings, describe what they want in return, and send exchange offers.

## Features

- Registration and JWT authentication.
- Listings with multiple photos, category-specific details, and exchange preferences.
- Search, filters, sorting, favorites, and public profiles.
- Incoming and outgoing exchange offers, acceptance, cancellation, and confirmation by both participants.
- SmartSwap matching and FairTrade estimated-value comparison.
- Notifications and profile/avatar settings.
- Admin tools for user blocking, listing moderation, categories, subcategories, and statistics.
- Responsive interface, animated light/dark themes, and English, Russian, and Tajik translations.
- Groq AI assistant for finding listings, comparing estimated values, and explaining exchanges.
- Browser voice dictation and read-aloud controls in the assistant; [usage and browser limitations](docs/technical/ASSISTANT_VOICE_RU.md).
- AI search with multilingual query expansion, editable listing drafts from photos, and admin AI usage/cost estimates.
- MultiSwap: 1–10 listings on each side, with unequal values allowed and atomic reservation of the whole bundle.

## Stack

Python, FastAPI, SQLAlchemy, PostgreSQL, Alembic, Pydantic, and plain HTML/CSS/JavaScript. The frontend is served by FastAPI; no Node.js build is required.

## Local setup

The project has been used with Python 3.13 and PostgreSQL 18. Run the following commands from the `tradeloop` folder. These examples use Windows PowerShell.

### 1. Install dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 2. Configure PostgreSQL

Create an empty database named `tradeloop` in PostgreSQL, using pgAdmin or SQL. Create a `.env` file in the project root, alongside `alembic.ini`:

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=tradeloop
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password

SECRET_KEY=replace_with_a_generated_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Replace the example credentials with your local PostgreSQL credentials. Generate a secret with:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output into `SECRET_KEY`. Keep `.env` out of Git.

### 3. Apply migrations

```powershell
python -m alembic upgrade head
```

Migrations create the schema; they do not create users, categories, or sample listings.

### 4. Start the application

```powershell
python -m uvicorn app.main:app --reload
```

- Website: http://127.0.0.1:8000
- Swagger API documentation: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Initial admin and categories

Register an account through the website. To make that account an administrator, run this SQL in your own database, replacing the username:

```sql
UPDATE users SET role = 'admin' WHERE username = 'your_username';
```

Sign in again, open Administration, and create these categories:

| Name | Slug | Example subcategories |
|---|---|---|
| Товары | `products` | Электроника, Одежда, Мебель, Спорт |
| Транспорт | `vehicles` | Автомобили, Мотоциклы, Велосипеды |
| Недвижимость | `properties` | Квартиры, Дома, Земельные участки |

Categories must exist before users can publish listings. To try a complete exchange, register two separate accounts and publish a listing under each.

## Permissions

### AI assistant (optional)

Add these settings to the local `.env` file:

```dotenv
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=qwen/qwen3.8-27b
```

Create a key in the [Groq console](https://console.groq.com/keys), paste it only into `.env`, and restart Uvicorn. Sign in and use the assistant button at the bottom of the site. The rest of the application works without a Groq key.

The backend calls [Groq's chat API](https://console.groq.com/docs/openai) and uses [local tool calling](https://console.groq.com/docs/tool-use/local-tool-calling). No separate MCP server is required. The assistant can search available public listings, read the current user's own listings, compare values, and retrieve SmartSwap matches for their available items. It has no SQL execution or write tools, even for admins.

Chat messages and relevant listing information are sent to Groq. The server does not attach account passwords, account emails, database credentials, or JWTs to model prompts; avoid putting secrets in your own messages. Conversation history is kept in browser memory and cleared when the account changes. Answers can be inaccurate and are not independent valuations.

The server allows one active chat request and eight requests per minute per user per process. Multi-worker deployments would need shared rate-limit storage for an installation-wide limit. A missing or invalid key, provider rate limit, or timeout produces an error state in the chat rather than breaking the website. Tests mock Groq responses and do not require a real key or consume API credits.

### Password recovery and email confirmation

The login page has a **Forgot password?** link. Settings show whether the saved email address is confirmed and let the user request a confirmation link. Confirmation is currently optional: existing accounts can continue using the site.

By default, `EMAIL_DELIVERY=local` saves emails privately in `.local/mail/`; nothing is sent to a real inbox. Request a link, open the newest matching `.eml` file in a text editor, and copy its full link into the browser. This directory is ignored by Git and is not served by the website. `APP_BASE_URL` must match the address where you run the site (default `http://127.0.0.1:8000`).

For real emails, set `EMAIL_DELIVERY=smtp`, `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, and a provider-approved `SMTP_FROM` in `.env`. Use `SMTP_SECURITY=starttls` (usually port 587) or `ssl` (usually port 465). Use an HTTPS `APP_BASE_URL` outside localhost, and restart the server after configuration changes. SMTP credentials stay in `.env`.

Confirmation links expire after 24 hours; reset links expire after 30 minutes. Each link works once, and requesting another replaces the previous link of the same type. Changing the email invalidates outstanding account links. Resetting a password invalidates previous login sessions. Requests have a cooldown and per-process limits; multiple server workers require shared rate-limit storage. Delivery failures are logged without private email content; they do not reveal whether an account exists.

### Trade chat

Open an exchange under **Trades** and click **Write a message** to discuss its terms. Text messages are stored in PostgreSQL, with a 2,000-character limit, earlier-message pagination, read receipts, and unread counts beside exchanges and in account navigation. Messages refresh every three seconds while the tab is visible; unread counts refresh every ten seconds. This version uses polling rather than WebSocket connections.

Only the two participants can read or send messages, including after an exchange closes. Admin status does not grant access to other users' conversations. Blocked accounts cannot use chat, and sending to a blocked participant is disabled. Failed sends preserve the draft; retrying the same submission does not duplicate it. Drafts stay in browser memory and clear on account changes. Apply `python -m alembic upgrade head` when installing these changes on another database.

### Account permissions

Users can publish a rating from 1 to 5 and an optional comment (up to 2,000 characters) on the exchange page after both participants confirm completion. Each participant can review the other person once per exchange. Reviews cannot be edited or deleted in this version. User profiles show received reviews, the review count, and the average rating; an account with no reviews has no rating yet. Only completed exchanges count, and reviewer emails are never included in public review responses.

Guests can browse listings and public profiles. Signed-in users can manage their own listings, profile, favorites, notifications, and exchanges. Only admins can manage categories, block users, moderate listings, and access site statistics.

Reserved or traded listings cannot be edited. Owners cannot reactivate a listing paused by an admin. An exchange completes after both participants confirm it. Permissions are checked by the backend.

## Project structure

```text
app/
  core/          # Configuration, authentication, and permission dependencies
  database/      # Database connection, model base, and Alembic migrations
  models/        # SQLAlchemy models
  schemas/       # Pydantic request and response schemas
  routers/       # API endpoints
  services/      # Exchange logic, matching, notifications, and uploads
  static/        # Website HTML, CSS, JavaScript, translations, and assets
  media/         # Uploaded listing photos and avatars
  main.py        # FastAPI application
tests/           # Backend and browser checks
design/          # Design notes and sample-image source records
```

## Checks

Backend integration tests require a running PostgreSQL instance and a configured database user with permission to create schemas:

```powershell
python -B -m unittest discover -s tests -v
```

The backend tests use a temporary PostgreSQL schema and temporary upload files.

With the application running and Google Chrome installed, run the browser checks:

```powershell
python -B tests/check_frontend.py --url http://127.0.0.1:8000
```

Browser checks use mocked API responses. Add `--screenshots` to save screenshots under `design/screens/`.

## Sample data and images

Existing local sample listings are demonstration data, not real exchange offers. Their cities and estimated values are illustrative. Image sources are recorded in `design/SAMPLE_DATA_SOURCES.json`. Installing this repository and running migrations does not import that local database or its sample records.

Uploaded files are stored in `app/media/`, while their paths are stored in PostgreSQL. Preserve both when backing up a local installation.

### Listing reports

Signed-in users can report another user's listing with a 10�2,000 character explanation. Each user can report a listing once. The Reports page shows only their own complaints, status and administrator response. Admins review complaints under Admin > Reports and can resolve or dismiss them with an explanation. Decisions do not automatically hide listings; existing moderation controls remain available. Complaint records retain the listing title if the listing is deleted. Trade disputes are a separate upcoming feature.


### Exchange disputes

Participants can open one dispute on an accepted or completed exchange. An open dispute blocks confirmation. Admins review disputes under Admin > Disputes; an admin cannot decide their own exchange. Cancelling an accepted exchange puts both listings on an administrator pause. Completed exchanges cannot be reversed. Details: [Disputes](docs/technical/DISPUTES.md).
