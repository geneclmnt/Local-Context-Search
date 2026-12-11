from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "search_index.db"

# Includes the folders to be searched on
# For testing purposes in the meantime
WATCHED_FOLDERS = [
    Path.home() / "Documents",
    Path.home() / "Desktop",
    Path.home() / "Downloads"
]

# Skip build files and folders
SKIP_FOLDERS = [
    "node_modules", "build",
    "dist","__pycache__",
    ".venv", ".git", ".vscode",
    "venv", ".idea", ".pytest_cache",
    "AppData", "AppData", "Local", "Temp"
]

FILE_EXTENSIONS = [
    ".txt", ".md", ".pdf", ".docx", ".xlsx", ".pptx",
    ".js", ".ts", ".py", ".java", ".c", ".cpp", ".h",
    ".html", ".css", ".json", ".xml", ".csv", "sql"
]

CHUNK_SIZE = 1000  # Number of characters per chunk
CHUNK_OVERLAP = 200  # Number of overlapping characters between chunks