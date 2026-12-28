import io
import subprocess
from pathlib import Path
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

PROJECT = Path(__file__).parent.parent
RAW = PROJECT / "data" / "raw"
TEXT = PROJECT / "data" / "text"
FOLDER_ID = "0AFrjTGVhSc2vUk9PVA"  # ACM-W Google Drive folder ID
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]   # read-only
SKIP = ["secret", "password", "sponsor", "contact", "il's",
        "textbooks", "logos"]                       # never download these

GOOGLE_DOC = "application/vnd.google-apps.document"
FOLDER = "application/vnd.google-apps.folder"
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"

def login():
    token = PROJECT / "token.json"
    if token.exists():
        creds = Credentials.from_authorized_user_file(str(token), SCOPES)
        if creds.valid:
            return creds
    flow = InstalledAppFlow.from_client_secrets_file(str(PROJECT / "credentials.json"), SCOPES)
    creds = flow.run_local_server(port=0)        # opens your browser to log in
    token.write_text(creds.to_json())            # remember the login for next time
    return creds

def list_folder(drive, folder_id):
    files, page = [], None
    while True:
        resp = drive.files().list(
            q=f"'{folder_id}' in parents and trashed = false",
            fields="nextPageToken, files(id, name, mimeType)",
            supportsAllDrives=True, includeItemsFromAllDrives=True,
            pageToken=page).execute()
        files += resp["files"]
        page = resp.get("nextPageToken")
        if not page:
            return files

def save(request, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    downloader = MediaIoBaseDownload(buf, request)
    done = False
    while not done:
        _, done = downloader.next_chunk()
    path.write_bytes(buf.getvalue())

def sync(drive, folder_id, rel=Path()):
    for f in list_folder(drive, folder_id):
        name = f["name"].replace("/", "-")
        if any(word in name.lower() for word in SKIP):
            print("Skipped:", rel / name)
            continue
        if f["mimeType"] == FOLDER:
            sync(drive, f["id"], rel / name)                       # go into subfolders
        elif f["mimeType"] == GOOGLE_DOC:
            req = drive.files().export_media(fileId=f["id"], mimeType="text/plain")
            save(req, TEXT / rel / f"{name}.txt")                  # Google turns it into text
            print("Doc:", rel / name)
        elif f["mimeType"] == DOCX:
            raw = RAW / rel / name
            save(drive.files().get_media(fileId=f["id"]), raw)
            out = TEXT / rel / f"{Path(name).stem}.txt"
            subprocess.run(["textutil", "-convert", "txt", "-output", str(out), str(raw)], check=True)
            print("Word:", rel / name)

drive = build("drive", "v3", credentials=login())
sync(drive, FOLDER_ID)
print("Done.")