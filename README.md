# La nave del rap

Full-stack concert listing and booking application built with Flask and Angular.

La nave del rap is an academic project (2nd year). It combines an Angular single-page site where visitors browse rap and urban music concerts and reserve tickets, a REST API, and a server-rendered administration panel, all on top of a SQLite database that is created and seeded on first run.

**Live demo:** <https://josemdelcampolopez.pythonanywhere.com>

![Python 3](https://img.shields.io/badge/Python-3-3776AB)
![Flask](https://img.shields.io/badge/Flask-backend-000000)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![Angular 22](https://img.shields.io/badge/Angular-22-DD0031)
![TypeScript 6.0](https://img.shields.io/badge/TypeScript-6.0-3178C6)
![PythonAnywhere](https://img.shields.io/badge/Hosted%20on-PythonAnywhere-1D9FD7)

## Preview

| Public concert listing (Angular) | Confirmed booking |
|---|---|
| ![Public listing of upcoming concerts](screenshots/listado-publico.png) | ![Confirmed ticket for Rels B booked by Lucía García Pérez](screenshots/entrada-reservada.png) |

| Concert management | Reservation management |
|---|---|
| ![Admin panel listing concerts](screenshots/admin-conciertos.png) | ![Admin panel listing reservations](screenshots/admin-reservas.png) |

## Features

**Public site**
- Concerts split into upcoming (nearest first) and past (most recent first).
- Cancelled and sold-out concerts are marked, and only scheduled upcoming concerts show the booking button.
- Concert details open in a ticket-shaped modal, animated with the View Transitions API where available and disabled under `prefers-reduced-motion`.

**Reservations**
- Booking form with field-by-field validation, 1 to 10 tickets and a live total price.
- The same rules are enforced again on the server before anything is stored.

**Administration** (`/admin`)
- Password-protected: every admin route requires a signed-in session.
- Create, edit and delete concerts, including cover image upload.
- Create, edit and delete users.
- List reservations, filter them by concert, edit or delete them.
- Export the reservations of a concert to an `.xlsx` file.

## Technology stack

| Area | Technology |
|---|---|
| Backend | Python 3, Flask with one blueprint per area |
| Persistence | SQLite through the standard library `sqlite3` module, parameterized SQL in repository modules |
| Public site | Angular 22 (standalone components, signals, router, template-driven forms), TypeScript 6.0 |
| Admin UI | Jinja2 templates and plain CSS |
| Excel export | Python standard library (`zipfile` + SpreadsheetML), no extra dependency |
| Tests | Vitest through the Angular unit-test builder |
| Hosting | PythonAnywhere |

## Architecture

```mermaid
flowchart LR
    B[Browser]
    A[Angular app]
    subgraph F[Flask]
        P[Public route: serves the built Angular app]
        API[REST API: /rest/...]
        L[Admin login: password + session]
        ADM[Admin blueprints: concerts, users, reservations]
        V[Validation]
        R[Repositories]
    end
    DB[(SQLite)]

    B --> P
    P --> A
    A -- "HttpClient, JSON" --> API
    B -- "Jinja2 pages" --> L
    L --> ADM
    API --> V
    ADM --> V
    API --> R
    ADM --> R
    R -- sqlite3 --> DB
```

- **Public site**: the Angular app in `frontend-angular/` is compiled and served by Flask from its `templates/` and `static/` folders. In development it runs on its own dev server and proxies `/server/` to Flask.
- **REST API**: `rutas/api.py` exposes the concert list, concert details and reservation creation as JSON.
- **Administration**: `rutas/conciertos.py`, `rutas/usuarios.py` and `rutas/reservas.py` render Jinja2 views and handle the form posts.
- **Persistence**: each table has a repository module in `model/`; `model/conexion.py` creates the schema and the initial data.

### Example flow: booking tickets

1. Angular loads the concerts from `GET /rest/obtener-conciertos` and groups them into upcoming and past.
2. The visitor opens a scheduled concert and goes to `/registro-reserva/:id`.
3. The form is validated in the browser and sent to `POST /rest/registrar-reserva-concierto`.
4. Flask validates the reservation again, checks that the concert exists and stores it, answering `201` (or `400` / `404` with the reason).
5. The reservation appears in the admin panel, where it can be edited or exported to Excel.

## Getting started

**Requirements:** Python 3. Node.js and npm are only needed to work on the Angular front end.

```bash
git clone https://github.com/josemdelcampolopez/nave-del-rap-conciertos.git
cd nave-del-rap-conciertos
pip install -r backend-flask/requirements.txt
cd backend-flask
```

The administration panel needs two environment variables: `ADMIN_PASSWORD` (the password you will type at `/admin`) and `FLASK_SECRET_KEY` (any random string, used to sign the session cookie). Without them the public site works and the panel stays locked.

macOS / Linux:

```bash
export ADMIN_PASSWORD="Admin pass"
export FLASK_SECRET_KEY="any-random-string"
python flask_app.py
```

Windows (PowerShell):

```powershell
$env:ADMIN_PASSWORD = "Admin pass"
$env:FLASK_SECRET_KEY = "any-random-string"
python flask_app.py
```

Then open <http://127.0.0.1:5000/conciertos> for the public site and <http://127.0.0.1:5000/admin> for the administration panel.

### Angular development

With Flask running, in a second terminal:

```bash
cd frontend-angular
npm install
npm start
```

Open <http://localhost:4200/conciertos>. `npm start` already runs `ng serve --proxy-config proxy.conf.json`, which forwards `/server/` to Flask on port 5000. The API base path is set in `src/app/servicio-conciertos.ts`: `/server/` for the dev server, `/` for the build served by Flask.

Unit tests: `npm test`.

## Demo data

On first run the SQLite database is created and seeded with:

- Past, upcoming and cancelled concerts, to show every state of the listing.
- Sample reservations on some of those concerts.
- Sample users for the administration panel.

The seed lives in `backend-flask/model/conexion.py`.

## Project structure

```text
backend-flask/
├── flask_app.py     Application entry point, registers the blueprints
├── rutas/           Blueprints: public site, REST API, admin views
├── model/           SQLite connection, seed data, repositories, validation
├── templates/       Admin views and the built Angular index.html
└── static/          Styles, concert images, built Angular assets
frontend-angular/
├── src/app/         Components, service, models and unit tests
├── public/          Favicon and fallback image
├── proxy.conf.json  Dev proxy to Flask
└── angular.json     Angular workspace configuration
```

## Technical highlights

- **One deployable app.** The Angular build is served by Flask, so the public site, the API and the admin panel run as a single web app on one host.
- **Validation on both sides.** The booking form mirrors the rules of `model/validaciones.py` for immediate feedback, while the server remains the one that decides what is stored.
- **Excel export without libraries.** The `.xlsx` file is assembled in memory with `zipfile` and SpreadsheetML.
- **Small persistence layer.** Plain `sqlite3` with parameterized queries grouped in repository modules, no ORM.
- **Signals-based UI.** Upcoming and past concerts are `computed` signals derived from a single list loaded from the API.

## Scope and limitations

This is an educational project, not production software.

- The administration panel is protected by a single shared password. There are no per-user admin accounts, login rate limiting or CSRF protection.
- User passwords are stored in plain text.
- Reservations are records only: there is no payment, capacity control or confirmation email.
- Whether a concert can be booked (date and status) is decided in the front end; the API only checks that the concert exists.
- The Angular build is copied into the Flask folders manually, and there are no automated tests for the backend.

## Author

[josemdelcampolopez](https://github.com/josemdelcampolopez)
