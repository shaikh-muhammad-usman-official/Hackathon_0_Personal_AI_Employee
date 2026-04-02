import json
import os
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
WATCHERS_DIR = Path(__file__).resolve().parent
CREDENTIALS_PATH = WATCHERS_DIR / "credentials" / "credentials.json"
TOKEN_PATH = WATCHERS_DIR / "credentials" / "token.json"
SESSION_PATH = WATCHERS_DIR / "credentials" / "auth_session.json"
REDIRECT_URI = "http://localhost:8080/"


def create_session() -> str:
    flow = InstalledAppFlow.from_client_secrets_file(
        str(CREDENTIALS_PATH),
        SCOPES,
        redirect_uri=REDIRECT_URI,
    )
    auth_url, state = flow.authorization_url(
        access_type="offline",
        prompt="consent",
        include_granted_scopes="true",
    )
    SESSION_PATH.write_text(
        json.dumps(
            {
                "code_verifier": flow.code_verifier,
                "state": state,
                "redirect_uri": REDIRECT_URI,
            }
        ),
        encoding="utf-8",
    )
    return auth_url


def finish_session(redirect_response: str) -> None:
    session = json.loads(SESSION_PATH.read_text(encoding="utf-8"))
    flow = InstalledAppFlow.from_client_secrets_file(
        str(CREDENTIALS_PATH),
        SCOPES,
        redirect_uri=session["redirect_uri"],
    )
    flow.code_verifier = session["code_verifier"]
    flow.fetch_token(authorization_response=redirect_response)
    TOKEN_PATH.write_text(flow.credentials.to_json(), encoding="utf-8")


if __name__ == "__main__":
    import sys

    if len(sys.argv) == 1:
        print(create_session())
    else:
        finish_session(sys.argv[1])
        print(TOKEN_PATH)
