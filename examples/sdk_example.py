"""Kayak scraper API: DataGuru Python SDK example.

Runs DataGuru's Kayak APIs and prints the JSON they return:
  - Kayak Car Rentals: $0.0009 per successful request ($0.90 per 1,000)
  - Kayak Flight Details: $0.0006 per successful request ($0.60 per 1,000)
  - Kayak Flight Search: $0.0006 per successful request ($0.60 per 1,000)
  - Kayak Stays Search: $0.0007 per successful request ($0.70 per 1,000)
  - Kayak Stay Details: $0.0006 per successful request ($0.60 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py kayak-cars
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def kayak_cars(dg):
    """Kayak Car Rentals: Scrape car rental deals, vehicle class comparisons, agency reviews, and branches from Kayak."""
    return dg.call(
        "kayak-cars",
        location="LAX",
    )


def kayak_flight_details(dg):
    """Kayak Flight Details: Retrieve route details, direct carriers, airline deals, layover insights, and contacts from Kayak."""
    return dg.call(
        "kayak-flight-details",
        origin="JFK",
        destination="LAX",
    )


def kayak_flights_search(dg):
    """Kayak Flight Search: Search flight routes, deals, prices, trends, and schedules on Kayak."""
    return dg.call(
        "kayak-flights-search",
        origin="JFK",
        destination="LAX",
    )


def kayak_stays_search(dg):
    """Kayak Stays Search: Search hotels and stays, nightly rates, ratings, filters, and seasonal prices on Kayak."""
    return dg.call(
        "kayak-stays-search",
        location="New York",
    )


def kayak_stay_details(dg):
    """Kayak Stay Details. Finds a URL with Kayak Stays Search first (both calls are billed)."""
    results = kayak_stays_search(dg)
    url = first_url(results, r"https://www\.kayak\.com/[\w%./?=&~-]+\.ksp")
    return dg.call("kayak-stay-details", hotel_url=url)


EXAMPLES = {
    "kayak-cars": kayak_cars,
    "kayak-flight-details": kayak_flight_details,
    "kayak-flights-search": kayak_flights_search,
    "kayak-stays-search": kayak_stays_search,
    "kayak-stay-details": kayak_stay_details,
}
DEFAULT = ['kayak-cars', 'kayak-flight-details', 'kayak-flights-search', 'kayak-stays-search', 'kayak-stay-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
