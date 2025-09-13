from googleapiclient.discovery import build
from google.oauth2 import service_account

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
SERVICE_ACCOUNT_FILE = "credentials.json"

def get_calendar_service():
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES
    )
    service = build("calendar", "v3", credentials=creds)
    return service

def list_events():
    service = get_calendar_service()
    events_result = service.events().list(
        calendarId="primary", maxResults=5, singleEvents=True,
        orderBy="startTime"
    ).execute()
    return events_result.get("items", [])
