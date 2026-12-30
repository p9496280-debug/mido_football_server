from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="MIDO FOOTBALL 27 SERVER")

# إعدادات اللعبة
GAME_CONFIG = {
    "game_name": "MIDO FOOTBALL 27",
    "maintenance": False,
    "maintenance_message": "اللعبة تحت التطوير، نعود قريباً!",
    "latest_version": "1.0.0",
    "min_supported_version": "1.0.0",
    "announcement": "أهلاً بكم في MIDO FOOTBALL 27!",
    "events": [
        {
            "id": "winter_event",
            "title": "Winter Brings Us Together",
            "active": True,
            "reward": 500
        }
    ]
}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"server": "MIDO FOOTBALL 27", "status": "online"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/game-config")
def get_game_config():
    return GAME_CONFIG
