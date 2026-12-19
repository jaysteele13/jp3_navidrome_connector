from utils.classes import ErrorResponse

CONNECTOR_PORT_NUMBER = 6769
CONNECTOR_API_PATH = "/connector"

# Absolute Path
ROOT = "/home/jay"
# Full path: /home/jay/Documents/databases/db.db
DB_PATH = f"sqlite:///{ROOT}/Documents/databases/db.db"
# Full Path: Navidrome Dir to upload music.
NAVIDROME_PATH = "/media/music/"

# Status Codes
DUPLICATE_ENTRY_RESP = ErrorResponse(reason="This is a duplicate song entry in the DB pal!", status_code=409)
INVALID_VALUES_RESP = ErrorResponse(reason="Values are not the correct type or are empty!", status_code=422)
DATABASE_UNAVAILABLE_RESP = ErrorResponse(reason="Database is not currently running / is unavailable.", status_code=503)
GENERIC_DB_ERROR = ErrorResponse(reason="Generic Database Error - GOD WHAT COULD THIS BE... PANIC!", status_code=500)


# Allowed File Types
ALLOWED_FILE_TYPES = ['mp3', 'opus', 'aac', 'm4a', 'flac', 'wav', 'webm', 'm3u']
