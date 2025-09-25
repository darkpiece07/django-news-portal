# NewsPortal (Django REST) - APIView version

**Project Summary**
Developed a role-based News Portal backend with Django REST Framework, JWT authentication, and secure CRUD APIs for managing news articles.

## Features
- Custom User model with roles: Reader, Reporter, Editor, Admin
- JWT authentication (SimpleJWT)
- CRUD endpoints for News with role-based and object-level permissions
- SQLite for easy local setup

## Tech Stack
- Python 3.x
- Django
- Django REST Framework
- djangorestframework-simplejwt
- SQLite

## Quick Start (local)
1. Clone the repo
2. Create and activate a virtualenv
3. Install requirements: `pip install -r requirements.txt`
4. Run migrations:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Create a superuser:
   ```
   python manage.py createsuperuser
   ```
6. Run server:
   ```
   python manage.py runserver
   ```

## Endpoints
- `POST /api/token/` : Obtain JWT (username & password)
- `POST /api/token/refresh/` : Refresh JWT
- `GET /api/news/` : List news (public)
- `POST /api/news/` : Create news (Reporter/Editor/Admin)
- `GET /api/news/<id>/` : Retrieve news (public)
- `PUT/PATCH /api/news/<id>/` : Update news (Editor/Admin or Reporter if owner)
- `DELETE /api/news/<id>/` : Delete news (Admin only)

## Roles & Permissions
- Reader: view-only
- Reporter: create & edit own articles
- Editor: create & edit any article
- Admin: full CRUD, including delete

## Notes
- The project is configured to use `news.User` as the custom user model. Use the Django admin to assign roles or create users via django shell.
- This demo uses SQLite for simplicity. For production, switch to PostgreSQL and disable `DEBUG`.

## License
MIT
