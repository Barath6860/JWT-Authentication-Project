# FastAPI JWT Authentication

A beginner-friendly REST API demonstrating user login, JSON Web Token (JWT) generation, token verification and protected endpoint access using Python and FastAPI.

## Features

- Login with predefined demonstration credentials
- Signed JWT access tokens using HS256
- 30-minute token expiration
- Protected endpoint that verifies the token before returning data
- Interactive API testing with Swagger UI

## Tech stack

| Technology | Purpose |
| --- | --- |
| Python | Backend language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| python-jose | JWT encoding and decoding |
| datetime | Token expiration |
| Swagger UI | API documentation and testing |

## Authentication workflow

```mermaid
sequenceDiagram
    participant U as Client
    participant A as FastAPI
    U->>A: POST /login (credentials)
    A->>A: Validate credentials and sign JWT
    A-->>U: Access token
    U->>A: GET /secure_data (token)
    A->>A: Verify signature and expiration
    A-->>U: Protected response (if valid)
```

A JWT consists of a header, payload and signature. The payload contains the username and the standard `exp` expiration claim. HS256 uses a shared secret to sign and verify the token. The payload is encoded, not encrypted.

## Project structure

```text
.
├── main.py
├── README.md
└── screenshots/
    ├── 01-login-input.png
    ├── 02-login-response.png
    ├── 03-token-input.png
    └── 04-secure-response.png
```

## Getting started

Run these commands from the project directory in Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install fastapi uvicorn "python-jose[cryptography]"
python -m uvicorn main:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs) in your browser.

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/login` | Validates demo credentials and returns a JWT |
| GET | `/secure_data` | Verifies the JWT and returns a protected message |
| GET | `/docs` | Interactive API documentation |

The current learning implementation accepts credentials and tokens as query parameters. Use these only in local testing, not production.

### 1. Login

Open `POST /login`, click **Try it out**, enter the demo credentials configured in `main.py`, and click **Execute**.

![Login parameters in Swagger UI](screenshots/01-login-input.png)

Successful response (HTTP 200):

```json
{
  "access token": "<generated JWT>"
}
```

![Successful token generation](screenshots/02-login-response.png)

### 2. Access protected data

Copy the token value from the login response. Open `GET /secure_data`, click **Try it out**, paste the token into the `token` field, and click **Execute**.

![Token submission in Swagger UI](screenshots/03-token-input.png)

Successful response (HTTP 200):

```json
{
  "Message": "Hello admin, this is secure endpoint"
}
```

![Successful protected endpoint response](screenshots/04-secure-response.png)

The screenshots are from the actual local test; passwords, tokens and URLs containing credentials have been redacted for public sharing.

## Code walkthrough

| Component | Purpose |
| --- | --- |
| `app = FastAPI()` | Creates the application |
| `ALGORITHM` | Selects HS256 signing |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Sets the 30-minute lifetime |
| `SECRET_KEY` | Signs and verifies tokens |
| `create_token(uname)` | Builds a payload and signs a JWT |
| `verify_token(token)` | Verifies the token and returns the username |
| `login(uname, password)` | Validates demo credentials and generates a token |
| `sec_data(token)` | Returns the protected message after verification |
| `HTTPException` | Produces HTTP errors when raised |

Core token-generation logic (using a timezone-aware timestamp):

```python
from datetime import datetime, timedelta, timezone

def create_token(uname: str):
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    payload = {"username": uname, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
```

The `exp` claim is recognized by python-jose. Using a custom `expire` key with a datetime object instead can cause a JSON serialization error and HTTP 500.

## Testing results

| Test | Result |
| --- | --- |
| Valid credentials | Passed — HTTP 200 and token returned |
| Valid token | Passed — HTTP 200 and protected message returned |
| Wrong credentials | Not verified; exception handling needs correction |
| Modified token | Not tested |
| Expired token | Not tested |
| Missing token | Not tested; expected HTTP 422 with current signature |

## Known limitations and improvements

This is a local learning project, not a production authentication system.

- Change `return HTTPException(...)` in the invalid-login branch to `raise HTTPException(...)`.
- Prefer HTTP 401 for invalid or expired tokens (the supplied code currently uses 400).
- Prefer `access_token` as the response key for future integrations.
- Replace hardcoded credentials with database-backed users and hashed passwords.
- Generate a strong random signing key, load it from environment variables, and never commit it.
- Move login credentials into the request body and JWTs into the `Authorization: Bearer <token>` header.
- Use HTTPS, require expiration claims, validate required identity claims, and implement authorization and revocation as needed.

Before publishing, replace any real or reused secrets in `main.py` and exclude `.env`, `venv/`, and `__pycache__/` with `.gitignore`.

## Learning outcomes

- REST API development with FastAPI
- Authentication vs. authorization
- JWT structure, signing, expiration and verification
- HTTP exception handling
- API testing using Swagger UI

These concepts provide a foundation for protecting management APIs and dashboards in future projects, including EventGuard.

