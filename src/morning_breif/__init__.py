import socket

from tabulate import tabulate

from . import caching as ca




def main() -> None:
    # check online if network availabe or do local if online
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        fNews = ca.write_cache()
        headers = ["article", "url"]
        # fNews= tabulat
        print(tabulate(fNews.items(), headers=headers,tablefmt="heavy_grid",maxcolwidths=[20, 30]))
        # for i, j in fNews.items():
        #     print(f"{i},    {j}")
        print(ca.fetch_weather())

    except OSError:
        oNews = ca.read_cache()
        for i, j in oNews.items():
            print(i, j)
        print(ca.fetch_weather())
