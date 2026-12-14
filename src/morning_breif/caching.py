# import argparse
import sqlite3

# import
from contextlib import closing
from pathlib import Path

import requests

# from . import breif as bf


def fetch_weather() -> str:

    query = requests.get(url=WEATHER_URL, timeout=5)
    j_obj = query.json()

    return (
        f"location is abuja latitude: {j_obj['latitude']} longitude: {j_obj['longitude']}\n"
        f"temperature: {j_obj['current']['temperature_2m']} and wind speed {j_obj['current']['wind_speed_10m']}"
    )

def fetch_stories(n_articles: int = 10) -> dict:
    url = "https://lobste.rs/hottest.json"
    query = requests.get(url=url, timeout=5)
    stories = {}
    j_obj = query.json()

    for item in j_obj[:n_articles]:
        stories[item["title"]] = item["url"]
    return stories


CACHE_DIR = Path.home() / ".cache" / "morning-brief"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = CACHE_DIR / "cache.db"

WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=9.247&longitude=6.9314"
    "&current=temperature_2m,wind_speed_10m"
    "&timezone=auto&forecast_days=1"
)


def write_cache(n_articles: int = 10) -> dict:
    story_dict = fetch_stories(n_articles)

    with closing(sqlite3.connect(DB_PATH)) as con, con:
        con.execute(
            "CREATE TABLE IF NOT EXISTS stories (name TEXT PRIMARY KEY, url TEXT)"
        )
        con.execute("DELETE FROM stories")
        con.executemany("INSERT INTO stories VALUES (?, ?)", story_dict.items())

    return story_dict


def read_cache() -> dict:
    if not DB_PATH.exists():
        return {}

    with closing(sqlite3.connect(DB_PATH)) as con:
        try:
            cur = con.execute("SELECT * FROM stories")
            return dict(cur.fetchall())
        except sqlite3.OperationalError:
            return {}
