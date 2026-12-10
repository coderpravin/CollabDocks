# CollabDocs — Collaborative Document Management API

CollabDocs is a Django REST Framework backend for managing users, workspaces, documents, comments, tags, document versions, and audit logs. It exposes a REST API; there is no web-based frontend in this repository. API requests can be explored with the included Postman collection.

> **Project status:** This is a learning/development project. Authentication is not fully integrated with the custom user records, and the API does not enforce authenticated access. Do not deploy it publicly without adding and testing appropriate authentication and permissions.

## Contents

- [Features](#features)
- [Technology](#technology)
- [Project structure](#project-structure)
- [Run locally](#run-locally)
- [API reference](#api-reference)
- [Filtering](#filtering)
- [Authentication and current limitations](#authentication-and-current-limitations)
- [Postman collection](#postman-collection)
- [Tests](#tests)

## Features

- **Users:** create, list, retrieve, update, and delete user records. User IDs are UUIDs; email and phone values are unique.
- **Workspaces:** create and manage workspaces, list their members, view a workspace summary, and add members with a role (`admin`, `editor`, or `viewer`).
- **Documents:** create and manage documents with `draft`, `published`, or `archived` status; filter and search documents.
- **Version history:** creating or updating a document creates a `DocumentVersion` containing a snapshot of its content.
- **Comments:** create and manage comments, including threaded replies.
- **Tags:** create and manage tags associated with documents.
- **Audit logs:** a Django `post_save` signal records document creation and updates.
- **Request logging:** middleware prints each request's method, path, response status, and elapsed time to the server console.
- **Data integrity:** a database constraint prevents the same user from being added to the same workspace more than once.

## Technology

| Component | Technology |
|---|---|
| Language | Python 3.14 |
| Web framework | Django 5.2 |
| API framework | Django REST Framework |
| Database | PostgreSQL |
| Database driver | Psycopg |
| Local database service | Docker Compose |
| API client | Postman |

## Project structure

| Path | Purpose |
|---|---|
| `config/` | Django settings and root URL configuration |
| `users/` | Custom user records and user API |
| `workspaces/` | Workspaces, memberships, and workspace API |
| `documents/` | Documents, versions, comments, tags, and related API |
| `audits/` | Audit log model and request logging middleware |
| `manage.py` | Django management commands |
| `CollabDockProje.postman_collection.json` | Postman requests for the API |

## Run locally

### Prerequisites

- Python 3.14
- Docker with the `docker compose` command

### 1. Create and activate a virtual environment

From the repository root:

```bash
python -m venv venv
```

Activate it:

```bash
# macOS / Linux
source venv/bin/activate

# Windows PowerShell
venv\Scripts\Activate.ps1
```

### 2. Install Python dependencies

There is currently no `requirements.txt` or other dependency manifest in the repository. Install the packages used by the project:

```bash
python -m pip install "Django==5.2.19" "djangorestframework==3.18.3" "djangorestframework-simplejwt==5.5.1" "psycopg[binary]==3.3.9"
```

### 3. Start PostgreSQL

```bash
docker compose up -d
```

The Compose file starts PostgreSQL on `localhost:5433`. The Django settings expect a database named `collabdocdb` and the local development credentials configured in `docker-compose.yml` and `config/settings.py`. These defaults are for local development only.

To stop the database service:

```bash
docker compose down
```

### 4. Apply migrations and start the API

```bash
python manage.py migrate
python manage.py runserver
```

The development server is available at `http://127.0.0.1:8000/`. API routes are under `/api/`; for example, `http://127.0.0.1:8000/api/documents/`.

## API reference

All IDs shown as `{id}` are UUIDs. The viewsets provide the listed collection and detail operations.

| Resource | Collection endpoint | Detail endpoint |
|---|---|---|
| Users | `GET`, `POST /api/users/` | `GET`, `PUT`, `PATCH`, `DELETE /api/users/{id}/` |
| Workspaces | `GET`, `POST /api/workspaces/` | `GET`, `PUT`, `PATCH`, `DELETE /api/workspaces/{id}/` |
| Workspace members | `GET`, `POST /api/workspace-members/` | `GET`, `PUT`, `PATCH`, `DELETE /api/workspace-members/{id}/` |
| Documents | `GET`, `POST /api/documents/` | `GET`, `PUT`, `PATCH`, `DELETE /api/documents/{id}/` |
| Document versions | `GET`, `POST /api/document-versions/` | `GET`, `PUT`, `PATCH`, `DELETE /api/document-versions/{id}/` |
| Comments | `GET`, `POST /api/comments/` | `GET`, `PUT`, `PATCH`, `DELETE /api/comments/{id}/` |
| Tags | `GET`, `POST /api/tags/` | `GET`, `PUT`, `PATCH`, `DELETE /api/tags/{id}/` |
| Audit logs | `GET`, `POST /api/audits/` | `GET`, `PUT`, `PATCH`, `DELETE /api/audits/{id}/` |

### Additional actions

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/workspaces/{id}/members/` | List a workspace's members |
| `GET` | `/api/workspaces/{id}/summary/` | Return the workspace name and member/document counts |
| `POST` | `/api/workspaces/{id}/add_member/` | Add a user to a workspace |
| `GET` | `/api/documents/{id}/versions/` | List a document's versions, newest first |
| `GET` | `/api/documents/{id}/stats/` | Return the document's comment, version, and tag counts |


## Filtering

Document listing supports the following query parameters. They can be combined.

```text
GET /api/documents/?status=draft
GET /api/documents/?workspace=<workspace_uuid>
GET /api/documents/?search=python
```

The `search` parameter searches document titles and content, case-insensitively.

Audit log listing supports filtering by actor and timestamp range:

```text
GET /api/audits/?actor=<user_uuid>
GET /api/audits/?start_date=2026-12-01
GET /api/audits/?end_date=2026-12-31
```

## Authentication and current limitations

- The project defines its own `users.User` model. It stores profile fields, but it is not configured as Django's `AUTH_USER_MODEL` and does not store passwords.
- The JWT endpoints use Django's authentication system; they are not currently connected to the custom `users.User` records.
- No default DRF permission policy is configured, so the API does not currently require authentication.
- Workspace creation and document version/audit actor assignment use the first custom user record in the database in places where an authenticated request user would normally be used. Create a user record before exercising those flows.
- The Postman collection is for API testing; it does not represent a production-ready authentication setup.

## Postman collection

The included [Postman collection](./CollabDockProje.postman_collection.json) contains example API requests.

To import it:

1. Open Postman and select **Import**.
2. Choose **Files**, then select `CollabDockProje.postman_collection.json`.
3. Open the imported collection and set request URLs to use your running server, for example `http://127.0.0.1:8000`.
4. Send requests to the endpoints listed above.


---

- **Creator:** Pravin Patil
- **Course:** BEL C23 — Python
- **Project:** Backend API using Django REST Framework and PostgreSQL

## Demo Video
**Loom Video:** https://www.loom.com/share/2563584df2a94f90b1f38df79286ad83