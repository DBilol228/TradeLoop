# TradeLoop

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