import os

from bivrotha import Bivrotha
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Bivrotha FastAPI quickstart")


def client(granted: bool) -> Bivrotha:
    # One client per request: consent is per visitor, and the SDK holds it on the client.
    b = Bivrotha(
        os.environ.get("BIVROTHA_BASE_URL", "https://edge.bivrotha.net"),
        api_key=os.environ.get("BIVROTHA_API_KEY", ""),
        property_id=os.environ.get("BIVROTHA_PROPERTY_ID"),
    )
    if granted:
        b.set_consent(["analytics"])  # without this the SDK sends nothing (fail-closed)
    return b


class Signup(BaseModel):
    account_id: str
    email: str | None = None
    consent: bool = False


@app.post("/signup")
def signup(body: Signup) -> dict:
    b = client(body.consent)
    try:
        sent = b.track("signed_up", {"plan": "free"}, {"accountId": body.account_id})
        b.identify(account_id=body.account_id, contact={"email": body.email} if body.email else None)
    except Exception as e:  # BivrothaError or network failure
        raise HTTPException(502, str(e)) from e
    return {"sent": sent}
