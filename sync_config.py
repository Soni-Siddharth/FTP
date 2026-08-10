import os

# Base URL of the deployed FastAPI sync server (server/main.py), e.g.
# "https://farm-to-plate-sync.onrender.com". Change this after you deploy
# to Render, or set the SYNC_SERVER_URL environment variable instead of
# editing this file.
SYNC_SERVER_URL = os.environ.get("SYNC_SERVER_URL", "https://farm-to-plate-sync.onrender.com")

# How often (seconds) the background sync worker pushes/pulls changes.
SYNC_INTERVAL_SECONDS = int(os.environ.get("SYNC_INTERVAL_SECONDS", "5"))
