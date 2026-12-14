# Morning Brief CLI

A lightweight Python command-line tool that fetches top stories from [Lobsters](https://lobste.rs/) and the current weather in Abuja, formats the articles into a clean terminal table using `tabulate`, and caches stories locally in SQLite for offline fallback.

## Features

* **Top Stories Feed:** Fetches the hottest articles from the Lobsters JSON API (`https://lobste.rs/hottest.json`).

* **Configurable Article Count:** Control how many stories are fetched and displayed using the `-n` / `--num-articles` flag (defaults to `10`).

* **Weather Report:** Displays current latitude, longitude, temperature (`2m`), and wind speed (`10m`) for Abuja via the Open-Meteo API.

* **Formatted Terminal Output:** Uses `tabulate` with `heavy_grid` formatting and column width wrapping (`maxcolwidths=[20, 30]`).

* **Offline SQLite Caching:** Automatically detects network connectivity (`8.8.8.8:53`). When offline, it reads the last saved stories from `~/.cache/morning-brief/cache.db` instead of failing.

## Project Structure

```
morning_brief/
├── __init__.py     # CLI entry point (argparse, connectivity check, tabulate output)
└── caching.py      # API fetching (Lobsters & Open-Meteo) and SQLite cache read/write

```

## Requirements

* Python 3.9+

* Dependencies:

  * `requests`

  * `tabulate`

Install the dependencies with:

```
pip install requests tabulate

```

## Usage

Run the tool as a module from the parent directory of the package:

```
# Fetch and display the default 10 stories + weather
python -m morning_brief

# Fetch a custom number of stories
python -m morning_brief -n 5
python -m morning_brief --num-articles 15

# Show CLI help
python -m morning_brief --help

```

### Example Output

```
┏━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ article              ┃ url                            ┃
┣━━━━━━━━━━━━━━━━━━━━━━╋━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
┃ Example Story Title  ┃ https://example.com/article    ┃
┗━━━━━━━━━━━━━━━━━━━━━━┻━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
location is abuja latitude: 9.25 longitude: 6.9375
temperature: 28.4 and wind speed 6.2


## Showcase

Running `python -m morning_brief -n 5` displays the top 5 Lobsters stories in a `heavy_grid` table alongside the current Abuja weather summary:

![Morning Brief CLI output showing a table of top Lobsters articles and Abuja weather](showcase.png)

```

## Caching & Offline Behavior

* Cache location: `~/.cache/morning-brief/cache.db`

* Schema: `stories (name TEXT PRIMARY KEY, url TEXT)`

* **Online:** Fetches fresh stories from Lobsters, replaces the existing cache rows, prints the formatted table, and fetches live weather.

* **Offline:** Falls back to `read_cache()` to display the previously saved stories table and prints `"Weather unavailable right now."`

## Notes

* Because `tabulate` wraps columns at `[20, 30]` characters, long URLs may wrap across multiple lines in the terminal.

* To prevent `IndexError` when requesting more articles than the API returns, `fetch_stories()` slices the API response (`j_obj[:n_articles]`).