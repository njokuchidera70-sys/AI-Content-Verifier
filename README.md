# AI Content Verifier

AI Content Verifier is a Django web app where a user uploads an image and the system checks it for C2PA content credentials, then shows a clear verdict. It is for people who buy and sell online or use dating apps and want to know where an image came from.

**Learner:** Chidera Njoku · **Student number:** 0705026441083 · **Supervisor:** Mr. Jeff

## Problem

It is hard to tell if an image was made by AI, edited, or taken straight from a camera. Most people just guess. This app reads the credentials attached to the image file and explains what they show, and what they do not prove.

## Features

- Register, log in and log out
- Upload an image (JPEG, PNG and other supported types)
- Check the image for C2PA content credentials using Python
- Show a verdict in a few seconds, with a plain-language explanation, the signer and the tool used (where available)
- Four verdicts, including "Credentials invalid or tampered" for images whose credentials fail validation
- Save every scan so users can see their history on a My Scans page
- Scan details page, and users can delete their own scans
- Admin page to view and manage all scans, with filters by verdict and date
- Friendly error messages for corrupt files and unsupported formats

Note: an image with no credentials is shown as "unknown", not "real". Valid credentials show who signed the image and what was done to it, not that the scene is real.

## User Roles

| Role | What they can do |
| --- | --- |
| User | Register, log in, upload images, see their own scans, delete their own scans |
| Admin | Everything a user can do, plus view and manage all scans in the Django admin |

## Tech Stack

| Part | Technology |
| --- | --- |
| Language | Python 3.14 |
| Framework | Django 6.1 |
| Database | SQLite |
| Frontend | Django templates and CSS |
| C2PA reading | c2pa-python library |
| Testing | Django test framework |

## Setup

### Requirements

- Python 3.10 or newer
- Git

### Installation

```bash
git clone https://github.com/njokuchidera70-sys/AI-Content-Verifier.git
cd AI-Content-Verifier
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
pip install -r requirements.txt
```

### Environment variables

Copy the example file and fill in your own values:

```bash
cp .env.example .env
```

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django secret key |
| `DJANGO_DEBUG` | `True` for development, `False` for production |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated host names |
| `DB_ENGINE`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | Database connection |

### Database

```bash
python manage.py migrate
python manage.py createsuperuser
```

### Run the application

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Running the Tests

```bash
python manage.py test
```

## Demo Accounts

Create your own admin account with `createsuperuser`. Ask your supervisor for any demo login details. Do not publish passwords in this file.

## Project Documents

| Document | Location |
| --- | --- |
| Proposal | `docs/` |
| Requirements (SRS) | `docs/` |
| Work Breakdown Structure | `docs/` |
| Design (ERD, URL map, wireframes) | `docs/` |
| Test plan | `docs/` |

## Screenshots

Screenshots will be added when the main pages are done.