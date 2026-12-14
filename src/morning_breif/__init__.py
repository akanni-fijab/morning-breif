import argparse
import socket

from tabulate import tabulate

from . import caching as ca


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fetch weather and top Lobsters stories into a local SQLite cache."
    )
    parser.add_argument(
        "-n",
        "--num-articles",
        type=int,
        default=10,
        help="Number of articles to fetch (default: 10)",
    )
    args = parser.parse_args()
    # check online if network availabe or do local if online
    try:
        with socket.create_connection(("8.8.8.8", 53), timeout=5):
            fNews = ca.write_cache(args.num_articles)
            headers = ["article", "url"]
        # fNews= tabulat
            print(
            tabulate(
                fNews.items(),
                headers=headers,
                tablefmt="heavy_grid",
                maxcolwidths=[20, 30],
            )
        )
        # for i, j in fNews.items():
        #     print(f"{i},    {j}")
        print(ca.fetch_weather())

    except OSError:
        oNews = ca.read_cache()
        headers = ["article", "url"]
        print(
            tabulate(
                oNews.items(),
                headers=headers,
                tablefmt="heavy_grid",
                maxcolwidths=[20, 30],
            )
        )

        print("Weather unavailable right now.")
