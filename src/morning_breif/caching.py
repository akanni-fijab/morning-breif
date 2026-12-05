import sqlite3
from contextlib import closing
from pathlib import Path

import requests

from . import breif as ld

CACHE_DIR = Path.home() / ".cache" / "morning-breif"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = CACHE_DIR / "cache.db"


# DB_PATH = "cache.db"


def write_cache():
    story_dict = ld.fetch_stories()

    with closing(sqlite3.connect(DB_PATH)) as con:
        con.execute("CREATE TABLE IF NOT EXISTS stories (name TEXT, url TEXT)")
        con.execute("DELETE FROM stories")
        con.executemany("INSERT INTO stories VALUES (?, ?)", story_dict.items())

    return story_dict


def read_cache() -> dict:
    with closing(sqlite3.connect(DB_PATH)) as con:
        cur = con.execute("SELECT * FROM stories")
        return dict(cur.fetchall())


def fetch_weather() -> str:
    url = "https://api.open-meteo.com/v1/forecast?latitude=9.247&longitude=6.9314&current=temperature_2m,wind_speed_10m&timezone=auto&forecast_days=1"
    query = requests.get(url=url, timeout=5)
    #  = {}
    j_obj = query.json()
    return f"location is abuja lattitude: {j_obj['latitude']} longitude: {j_obj['longitude']} \n temperature: {j_obj['current']['temperature_2m']} and wind speed {j_obj['current']['wind_speed_10m']}"
