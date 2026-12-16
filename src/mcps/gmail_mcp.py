import base64
from email.message import EmailMessage
from pathlib import Path
from typing import Optional
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from mcp.server.mcpserver import MCPServer

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]
CREDENTIALS_PATH = Path(os.getenv("GMAIL_CREDENTIALS_PATH", "secrets/credentials.json"))
TOKEN_PATH = Path(os.getenv("GMAIL_TOKEN_PATH", "secrets/token.json"))


mcp =MCPServer("GmailSender")


def _get_gmail_service():
    creds: Optional[Credentials] = None

    if TOKEN_PATH.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CREDENTIALS_PATH.exists():
                raise FileNotFoundError(f"Missing credentials.json at {CREDENTIALS_PATH}")
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_PATH), SCOPES)
            creds = flow.run_local_server(port=0)

        TOKEN_PATH.parent.mkdir(parents=True, exist_ok=True)
        TOKEN_PATH.write_text(creds.to_json(), encoding="utf-8")

    return build("gmail", "v1", credentials=creds)


@mcp.tool()
def send_gmail_message(to: str, subject: str, body: str) -> dict:
    """Send an email via Gmail API using OAuth 2.0 credentials."""
    service = _get_gmail_service()

    message = EmailMessage()
    message["To"] = to
    message["Subject"] = subject
    message.set_content(body)

    encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode("utf-8")
    sent = (
        service.users()
        .messages()
        .send(userId="me", body={"raw": encoded_message})
        .execute()
    )

    return {
        "status": "sent",
        "message_id": sent.get("id"),
        "to": to,
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")