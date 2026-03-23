# Content Monitoring & Flagging System

A Django REST Framework backend that ingests content items, scores keyword matches, generates flags, and supports a human review workflow with suppression rules.

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Backend Framework | Django + Django REST Framework |
| Database | MySQL |
| Language | Python 3 |
| Content Source | Mock JSON dataset |

---

## Project Structure

```
Content_Monitoring/
├── flags/
│   ├── models.py        # Keyword, ContentItem, Flag models
│   ├── serializers.py   # KeywordSerializer, FlagSerializer, FlagUpdateSerializer
│   ├── views.py         # APIView based views (thin, no business logic)
│   ├── services.py      # Scan, scoring, suppression logic
│   └── urls.py          # App-level URL routing
├── Content_Monitoring/
│   ├── settings.py      # Project settings
│   └── urls.py          # Project-level URL routing
├── .env                 # Your local environment variables (never pushed)
├── .env.example         # Example env file (safe to push)
├── .gitignore
├── requirements.txt
└── manage.py
```

---

## Setup Instructions

### Step 1 — Clone the Repository

```bash
git clone <your-repo-url>
cd Content_Monitoring
```

---

### Step 2 — Create Virtual Environment

```bash
python -m venv myenv
```

Activate it:

```bash
# Windows
myenv\Scripts\activate

# Mac / Linux
source myenv/bin/activate
```

---

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:

| Package | Purpose |
|---------|---------|
| Django | Web framework |
| djangorestframework | REST API support |
| mysqlclient | MySQL database connector |
| python-dotenv | Reads variables from .env file |

---

### Step 4 — Generate a Secret Key

Run this command to generate a secure Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Example output:
```
32kx5jh5ex7)g$umch@f)7dvio+3^6bt%cu7@@r&y@3equ=_*3v
```

Copy this key — you will need it in the next step.

---

### Step 5 — Create `.env` File

Create a file named `.env` in the root of your project:

```env
SECRET_KEY=your-generated-secret-key-here
DEBUG=True
DB_NAME=data_moniter
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306
```

Replace:
- `your-generated-secret-key-here` → paste the key you generated in Step 4
- `your-mysql-password` → your actual MySQL password

> **Important:** Never push `.env` to GitHub. It is already listed in `.gitignore`.

---

### Step 6 — `.env.example` File

This file is already included in the repository. It shows which variables are required without exposing real values:

```env
SECRET_KEY=your-django-secret-key-here
DEBUG=True
DB_NAME=your-database-name
DB_USER=your-mysql-username
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306
```

---

### Step 7 — Configure `settings.py`

Make sure your `settings.py` looks like this:

```python
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key loaded from .env
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-default-key-for-dev')

# Debug mode loaded from .env
DEBUG = os.getenv('DEBUG', 'True') == 'True'

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'flags',
]

# Database loaded from .env
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '3306'),
    }
}
```

---

### Step 8 — Create MySQL Database

Open MySQL and run:

```sql
CREATE DATABASE data_moniter;
```

---

### Step 9 — Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Step 10 - Django Admin
```
Access the admin panel at: `http://127.0.0.1:8000/admin/`

### Create Superuser
    python manage.py createsuperuser

### Features
- View and search Keywords
- View and filter ContentItems by source
- View and filter Flags by status (pending / relevant / irrelevant)
- Search flags by keyword name or content title
```

### Step 11 — Start the Server

```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

---

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/keywords/` | Create a keyword to monitor |
| POST | `/scan/` | Trigger a scan against mock data |
| GET | `/flags/` | List all generated flags |
| PATCH | `/flags/{id}/` | Update flag review status |

---

## Sample curl Requests

### 1. Create Keywords

```bash
curl -X POST http://127.0.0.1:8000/keywords/ \
  -H "Content-Type: application/json" \
  -d '{"name": "django"}'

curl -X POST http://127.0.0.1:8000/keywords/ \
  -H "Content-Type: application/json" \
  -d '{"name": "python"}'

curl -X POST http://127.0.0.1:8000/keywords/ \
  -H "Content-Type: application/json" \
  -d '{"name": "automation"}'

curl -X POST http://127.0.0.1:8000/keywords/ \
  -H "Content-Type: application/json" \
  -d '{"name": "data pipeline"}'
```

### 2. Trigger a Scan

```bash
curl -X POST http://127.0.0.1:8000/scan/
```

### 3. List All Flags

```bash
curl http://127.0.0.1:8000/flags/
```

### 4. Mark Flag as Irrelevant

```bash
curl -X PATCH http://127.0.0.1:8000/flags/1/ \
  -H "Content-Type: application/json" \
  -d '{"status": "irrelevant"}'
```

### 5. Mark Flag as Relevant

```bash
curl -X PATCH http://127.0.0.1:8000/flags/1/ \
  -H "Content-Type: application/json" \
  -d '{"status": "relevant"}'
```

### 6. Invalid Status (Error Example)

```bash
curl -X PATCH http://127.0.0.1:8000/flags/1/ \
  -H "Content-Type: application/json" \
  -d '{"status": "approved"}'
```

Response:
```json
{"status": ["Invalid status value."]}
```

---

## Content Source

> **Mock dataset was used** instead of a public API — kept simple and self-contained as allowed by the assignment.

The mock data is defined in `views.py`:

```json
[
    {
        "title": "Learn Django Fast",
        "body": "Django is a powerful Python framework for building web apps.",
        "source": "Blog A",
        "last_updated": "2026-03-20T10:00:00Z"
    },
    {
        "title": "Cooking Tips",
        "body": "Best recipes for beginners who love automation in the kitchen.",
        "source": "Blog B",
        "last_updated": "2026-03-20T10:00:00Z"
    },
    {
        "title": "Data Pipeline Best Practices",
        "body": "How to build reliable data pipelines using Python and automation tools.",
        "source": "Blog C",
        "last_updated": "2026-03-20T10:00:00Z"
    }
]
```

---

## Matching Logic

| Match Type | Score |
|------------|-------|
| Keyword equals entire title | 100 |
| Keyword appears inside title | 70 |
| Keyword appears only in body | 40 |
| No match found | 0 — no flag created |

---

## Suppression Logic

This is the core business rule of the system.

- When a flag is marked **irrelevant**, the content's `last_updated` value is saved in `last_updated_at_review`
- On every future scan, if `content.last_updated <= flag.last_updated_at_review`, the flag stays suppressed
- If the content's `last_updated` is newer than `last_updated_at_review`, the flag resets to **pending**

### Testing Suppression Step by Step

```bash
# Step 1 - Create keyword
curl -X POST http://127.0.0.1:8000/keywords/ \
  -H "Content-Type: application/json" \
  -d '{"name": "django"}'

# Step 2 - Run scan (flag created with status=pending)
curl -X POST http://127.0.0.1:8000/scan/

# Step 3 - Mark flag as irrelevant
curl -X PATCH http://127.0.0.1:8000/flags/1/ \
  -H "Content-Type: application/json" \
  -d '{"status": "irrelevant"}'

# Step 4 - Scan again (flag stays suppressed)
curl -X POST http://127.0.0.1:8000/scan/

# Step 5 - Verify flag is still irrelevant
curl http://127.0.0.1:8000/flags/
```

---

## Valid Flag Status Values

| Status | Meaning |
|--------|---------|
| `pending` | Newly created, not yet reviewed |
| `relevant` | Reviewer marked as a valid match |
| `irrelevant` | Reviewer marked as not a match — suppressed on future scans |

---

## Assumptions & Trade-offs

- **Mock dataset used** instead of a public API — kept simple and self-contained as allowed by the assignment
- **MySQL** used as the database with credentials stored in `.env`
- **Exact match** means the keyword string equals the entire title
- **Partial match** means the keyword is a substring found inside the title
- **Multi-word keywords** like `data pipeline` correctly score 70 when found as a substring in the title
- **`last_updated`** is taken from the external source, not auto-generated — this is intentional so suppression logic correctly tracks when source content actually changed
- **Business logic** lives entirely in `services.py` — views only handle request and response
- **`FlagUpdateSerializer`** restricts PATCH to only the `status` field — prevents accidental writes to score or other fields
- **Fallback SECRET_KEY** is provided for development purposes only — always set a strong key in `.env` for production

---

## Notes

- The `.env` file is excluded from version control via `.gitignore`
- Use `.env.example` as a reference to create your own `.env`
- All sensitive credentials are loaded via `python-dotenv` — never hardcoded
