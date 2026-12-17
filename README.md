# Bivrotha FastAPI quickstart

A FastAPI service that sends consented sign-up events and identities to Bivrotha with the Python SDK.

## What it shows

1. **Consent first.** The Python SDK is fail-closed: `track` and `identify` return `False` and send nothing until `set_consent(["analytics"])` is called.
2. **Track.** `signed_up` for the account.
3. **Identify.** The account plus its email; the edge tokenises the email.

## Run

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your property id and secret
uvicorn main:app --env-file .env --reload
```

```sh
curl -X POST localhost:8000/signup -H 'content-type: application/json' \
  -d '{"account_id":"user_123","email":"jane@example.com","consent":true}'
# {"sent":true}
curl -X POST localhost:8000/signup -H 'content-type: application/json' \
  -d '{"account_id":"user_123"}'
# {"sent":false}
```

## Environment

| Variable | Meaning |
| --- | --- |
| `BIVROTHA_BASE_URL` | Edge URL, default `https://edge.bivrotha.com` |
| `BIVROTHA_PROPERTY_ID` | Property id |
| `BIVROTHA_API_KEY` | Property secret (keep private) |

Needs Python 3.10+. The SDK is not on PyPI yet, so `requirements.txt` installs it from GitHub (`bivrotha-python`). Switch to `bivrotha>=0.1.0` once published.
