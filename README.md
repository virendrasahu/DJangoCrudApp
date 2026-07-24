# Django CRUD Application (MongoDB Atlas)

A production-ready Django CRUD app backed by MongoDB Atlas, prepared for deployment on [Render](https://render.com).

## Features

- Create, read, update, and delete student records
- MongoDB Atlas database via official `django-mongodb-backend`
- Unique email validation
- Toastify success/error notifications
- Bootstrap UI with delete confirmation modal
- WhiteNoise static file serving
- Gunicorn + Procfile for Render

## Tech stack

| Layer        | Technology                          |
|--------------|-------------------------------------|
| Framework    | Django 5.2                          |
| Database     | MongoDB Atlas                       |
| ORM bridge   | django-mongodb-backend              |
| WSGI server  | Gunicorn                            |
| Static files | WhiteNoise                          |
| Hosting      | Render                              |

## Project structure

```
CRUD Application/
├── app/                    # Django app (models, views, templates, urls)
├── mongo_migrations/       # MongoDB-compatible contrib migrations
├── project/                # Project settings, WSGI, URLconf
├── manage.py
├── requirements.txt        # Python dependencies
├── Procfile                # Gunicorn process definition (Render)
├── build.sh                # Render build script
├── .env.example            # Sample environment variables
├── .gitignore              # Git ignore rules
└── README.md
```

## Local setup

### 1. Prerequisites

- Python 3.10+
- A MongoDB Atlas cluster and connection string
- Git

### 2. Clone and create a virtual environment

```bash
git clone https://github.com/<YOUR_USERNAME>/<YOUR_REPO>.git
cd <YOUR_REPO>

python -m venv venv

# Windows PowerShell
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and set at least:

| Variable       | Description                                      | Example (local)              |
|----------------|--------------------------------------------------|------------------------------|
| `SECRET_KEY`   | Django secret key                                | long random string           |
| `DEBUG`        | Enable debug mode                                | `True`                       |
| `ALLOWED_HOSTS`| Comma-separated hosts                            | `localhost,127.0.0.1`        |
| `MONGODB_URI`  | MongoDB Atlas connection URI                     | `mongodb+srv://...`          |
| `MONGODB_DB_NAME` | Database name                                 | `crud`                       |

Generate a strong `SECRET_KEY`:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Run migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Production notes

- Never commit `.env` (it is listed in `.gitignore`).
- Set `DEBUG=False` in production.
- Set `SECRET_KEY`, `MONGODB_URI`, `ALLOWED_HOSTS`, and `CSRF_TRUSTED_ORIGINS` in the host’s environment.
- WhiteNoise serves collected static files from `STATIC_ROOT` (`staticfiles/`).
- Gunicorn serves the WSGI app defined in `project.wsgi`.

## Deploy to Render (MongoDB Atlas)

### A. Prepare MongoDB Atlas

1. In Atlas → **Network Access**, allow access from anywhere (`0.0.0.0/0`) or Render’s IPs.
2. In Atlas → **Database Access**, create a database user with a strong password.
3. Copy the connection string (`mongodb+srv://...`).

### B. Push code to GitHub

See the Git commands in the section below.

### C. Create a Render Web Service

1. Go to [https://dashboard.render.com](https://dashboard.render.com) → **New** → **Web Service**.
2. Connect your GitHub repository.
3. Configure:

   | Setting            | Value                                      |
   |--------------------|--------------------------------------------|
   | Runtime            | Python                                     |
   | Build Command      | `chmod +x build.sh && ./build.sh`          |
   | Start Command      | leave blank (uses `Procfile`) **or** `gunicorn project.wsgi:application` |
   | Instance type      | Free (or paid)                             |

4. Add environment variables in Render → **Environment**:

   | Key                     | Value                                              |
   |-------------------------|----------------------------------------------------|
   | `SECRET_KEY`            | generated secret key                               |
   | `DEBUG`                 | `False`                                            |
   | `ALLOWED_HOSTS`         | `.onrender.com` (or your custom domain)            |
   | `CSRF_TRUSTED_ORIGINS`  | `https://your-service-name.onrender.com`           |
   | `MONGODB_URI`           | your Atlas connection string                       |
   | `MONGODB_DB_NAME`       | `crud`                                             |
   | `PYTHON_VERSION`        | `3.12.8` (optional, recommended)                   |

5. Click **Create Web Service** and wait for the build to finish.
6. After deploy, open `https://your-service-name.onrender.com`.

Update `CSRF_TRUSTED_ORIGINS` and `ALLOWED_HOSTS` once you know the exact Render URL.

## Files created or updated for production

| File | Purpose |
|------|---------|
| `project/settings.py` | Loads secrets from env; WhiteNoise; production security headers |
| `requirements.txt` | Pinned dependency ranges for install on Render |
| `Procfile` | Tells Render to run Gunicorn |
| `build.sh` | Installs deps, runs `collectstatic` and `migrate` |
| `.gitignore` | Ignores venv, `.env`, caches, `staticfiles/` |
| `.env.example` | Template for required environment variables |
| `README.md` | Setup and deployment documentation |

## License

This project is provided as-is for learning and deployment practice.
