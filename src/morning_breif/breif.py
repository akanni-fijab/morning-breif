# import json

import requests


def fetch_stories() -> dict:
    url = "https://lobste.rs/hottest.json"
    query = requests.get(url=url, timeout=5)
    stories = {}
    j_obj = query.json()
    for i in range(10):
        stories[j_obj[i]["title"]] = f"{j_obj[i]['url']}"
        # print(f"{i}.", )
    return stories

# print(fetch_stories())

# sing = fetch_stories()
# for i in range(1, len(sing)):
#     print(i, sing[i])

# print(fetch_stories())
