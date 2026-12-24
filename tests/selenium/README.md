# Converse — Selenium UI Tests

A small Selenium + pytest suite for checking the Converse companion-builder flow.

## What is covered

- Required-field validation when the companion form is submitted empty.
- Successful companion creation using valid form values, verified by the application's redirect to the newly created companion page.

The tests use the form labels and validation messages defined in `components/CompanionForm.tsx`.

## Prerequisites

- Python 3.10 or later
- Microsoft Edge installed
- The Converse Next.js application running locally
- A Converse account that can create companions (the route is protected by Clerk and creation may be limited by the user's plan)

Selenium Manager, included with Selenium 4, manages the matching Edge driver automatically. You do not need to download or hardcode an `msedgedriver.exe` path.

## Setup

Run these commands from this directory:

```bash
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

Install dependencies and configure the test URL:

```bash
pip install -r requirements.txt
Copy-Item .env.example .env
```

The defaults in `.env.example` assume the app is available at `http://localhost:3000`.

## Run the tests

Start the Converse application in a separate terminal, then run:

```bash
pytest -v
```

The first test run may open an Edge window at the Clerk sign-in page. Sign in to the local application in that window, return to the terminal, and press Enter when prompted. The tests then continue against the authenticated session.

To use a dedicated, persistent Edge profile, set `EDGE_USER_DATA_DIR` in `.env` to a separate folder created for automation. Do not point it at your everyday Edge profile. Leave it blank to use Selenium's temporary browser profile.

## Configuration

| Variable | Purpose | Default |
|---|---|---|
| `BASE_URL` | Local Converse application URL | `http://localhost:3000` |
| `HEADLESS` | Run Edge without a visible window (`1`/`0`) | `0` |
| `EDGE_USER_DATA_DIR` | Optional dedicated Edge profile directory | Empty |
| `EDGE_PROFILE_DIRECTORY` | Profile name inside that directory | `Default` |

## Notes

- The successful-creation test writes a real companion to the configured backend. It uses a unique name for each run; use a development/test database.
- The test requires an authenticated Clerk session and permission to create a companion.
- These are browser-level smoke tests, not a complete test suite for authentication, billing, database behavior, or AI voice sessions.
