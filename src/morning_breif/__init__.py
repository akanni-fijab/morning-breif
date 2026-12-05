import requests

from . import caching as ca


def main() -> None:
    # check online if network availabe or do local if online
    try:
        fNews = ca.write_cache()
        for i, j in fNews.items():
            print(f"{i},    {j}")
        print(ca.fetch_weather())

    except requests.RequestException:
        oNews = ca.read_cache()
        for i, j in oNews.items():
            print(i, j)


if __name__ == "__main__":
    main()
