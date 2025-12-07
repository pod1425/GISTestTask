from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request

SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]


def _get_service():
    """
    Initializes and returns a Google Sheets service client.

    Requires a valid 'client_secret.json' file downloaded from Google Cloud
    with OAuth 2.0 credentials. If 'token.json' does not exist or is invalid,
    a local OAuth flow will be triggered to authorize access.
    :return: Ready to use service for accessing google sheets
    """
    creds = None

    try:
        creds = Credentials.from_authorized_user_file("../local/token.json", SCOPES)
    except Exception:
        print("Couldnt obtain token.json")

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "../local/client_secret.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("../local/token.json", "w") as token:
            token.write(creds.to_json())

    return build("sheets", "v4", credentials=creds)


def get_data(sheet_id, page_name, start_cell, end_cell):
    """
    Retrieves data from a specified range in a Google Sheets page.
    Requires prior authentication via '_get_service()' or existing token.json, and a valid 'client_secret.json'.
    The authenticated user must have read access to the specified sheet.
    :param sheet_id: Google Sheet ID (from URL)
    :param page_name: name of the page from which data is retrieved
    :param start_cell: Top-left cell of the range (e.g., "A1")
    :param end_cell: Bottom-right cell of the range (e.g., "L300")
    :return: Dictionary containing the response from Sheets API, including 'values' key
    """
    service = _get_service()

    range_name = page_name + "!" + start_cell + ":" + end_cell

    return service.spreadsheets().values().get(
        spreadsheetId=sheet_id,
        range=range_name
    ).execute()
