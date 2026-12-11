"""Serve the chapter's built Vue app and research API on one local origin."""

import os
import sys
from pathlib import Path

import uvicorn
from dotenv import load_dotenv
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware


ROOT = Path(__file__).resolve().parent
DIST = ROOT / "frontend" / "dist"


def main() -> None:
    if not (DIST / "index.html").is_file():
        raise SystemExit("Build the Vue frontend before starting the server.")

    load_dotenv(ROOT / ".env")
    os.environ.setdefault("NOTES_WORKSPACE", str(ROOT / "notes"))
    sys.path.insert(0, str(ROOT / "backend" / "src"))
    from main import create_app

    app = create_app(enable_cors=False)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])
    app.mount("/", StaticFiles(directory=DIST, html=True))
    uvicorn.run(app, host="127.0.0.1", port=5174)


if __name__ == "__main__":
    main()
