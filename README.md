# Django URL Shortener

A small Django app to shorten URLs, provide per-user analytics, generate QR codes, and manage links with authentication. The app is hosted on Render and uses NeonDB for its PostgreSQL-compatible database.

Features
- Shorten URLs (auto-generated short codes and optional custom aliases).
- Per-user authentication (signup / login / logout).
- Click analytics (redirect counts, per-URL stats).
- QR code generation and download for each shortened link.
- Admin interface and basic link management.

Quick Start (local)
1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Set required environment variables (example `.env` or your shell):

- `SECRET_KEY` — Django secret.
- `DATABASE_URL` — connection string for NeonDB (Postgres-compatible).
- `DEBUG` — `True` or `False`.
- `ALLOWED_HOSTS` — hostnames for deployment.

3. Run migrations and start the dev server:

```bash
python manage.py migrate
python manage.py createsuperuser  # optional: create admin
python manage.py runserver
```

Deployment
- The app is deployed on Render. The production `DATABASE_URL` is set to a NeonDB database instance.
- Ensure `ALLOWED_HOSTS` includes your Render service hostname and `SECRET_KEY` is secured.

Usage
- Visit the main page to shorten a URL or create a custom alias.
- Sign up and log in to view and manage your shortened links and analytics.
- Each shortened link records redirects so you can view click counts and basic analytics.
- Download a QR code for any shortened URL from the link details.

Project layout (key files)
- `app/` — main application: models, views, templates, and URL routes.
- `templates/` — `index.html`, `login.html`, `signup.html`.
- `url_shortner/settings.py` — Django settings (DB via `DATABASE_URL`).
- `manage.py` — Django CLI entrypoint.

Notes
- Database: NeonDB (Postgres-compatible) — connection via `DATABASE_URL`.
- Hosted on Render: configure environment variables and build commands on the Render dashboard.

Contributing
- Feel free to open issues or PRs. Keep changes small and focused.

License
- See the [LICENSE](LICENSE) file in the repository.
