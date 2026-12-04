# ебись оно конём блять
from fastapi import FastAPI
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from fastapi.staticfiles import StaticFiles

BASE = Path(__file__).parent
DIR = BASE / "files"
DIR.mkdir(exist_ok=True)

app = FastAPI()

@app.get("/api/files")
def list_files():
    result = []
    for f in DIR.iterdir():
        if not f.is_file():
            continue
        info = f.stat()
        result.append({
            "name": f.name,
            "size": info.st_size,
            "modified": datetime.fromtimestamp(info.st_mtime, tz=timezone.utc),
            "url": f"/files/{quote(f.name)}"
        })
    return result

app.mount("/files", StaticFiles(directory=DIR), name="files")
app.mount("/wwroot", StaticFiles(directory=BASE / "wwroot"), name="wwroot")
app.mount("/", StaticFiles(directory=BASE / "wwroot", html=True), name="site")

#я взорвался