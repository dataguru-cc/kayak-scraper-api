"""Kayak scraper API: asyncio + httpx example.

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
    python examples/async_example.py
    python examples/async_example.py kayak-cars
"""
import asyncio
import json
import os
import re
import sys

import httpx

API_KEY = os.environ.get("DATAGURU_API_KEY") or sys.exit("Set DATAGURU_API_KEY (https://dashboard.dataguru.cc)")
CONCURRENCY = 4  # requests in flight at once; stay within your plan's rate limit

# Entries marked needs_input hold a placeholder value: replace it, then run that API by name.
CALLS = {
    "kayak-cars": {
        "name": "Kayak Car Rentals",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/kayak/cars",
        "query": {},
        "body": {
            "location": "LAX"
        }
    },
    "kayak-flight-details": {
        "name": "Kayak Flight Details",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/kayak/flights/details",
        "query": {},
        "body": {
            "origin": "JFK",
            "destination": "LAX"
        }
    },
    "kayak-flights-search": {
        "name": "Kayak Flight Search",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/kayak/flights/search",
        "query": {},
        "body": {
            "origin": "JFK",
            "destination": "LAX"
        }
    },
    "kayak-stays-search": {
        "name": "Kayak Stays Search",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/kayak/stays/search",
        "query": {},
        "body": {
            "location": "New York"
        }
    },
    "kayak-stay-details": {
        "name": "Kayak Stay Details",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/kayak/stays/details",
        "query": {},
        "body": {
            "hotel_url": None
        },
        "from": {
            "api": "kayak-stays-search",
            "match": r"https://www\.kayak\.com/[\w%./?=&~-]+\.ksp",
            "param": "hotel_url"
        }
    }
}


class Runner:
    """Runs APIs concurrently. A detail API waits for the search it depends on; each call runs once."""

    def __init__(self, client):
        self.client = client
        self.limit = asyncio.Semaphore(CONCURRENCY)
        self.tasks = {}

    def run(self, name):
        if name not in self.tasks:
            self.tasks[name] = asyncio.ensure_future(self._run(name))
        return self.tasks[name]

    async def _run(self, name):
        call = CALLS[name]
        query, body = dict(call["query"]), dict(call["body"])
        if "from" in call:
            src = call["from"]
            match = re.search(src["match"], json.dumps(await self.run(src["api"])))
            if not match:
                raise RuntimeError(f"No URL found in the {src['api']} results")
            (query if src["param"] in query else body)[src["param"]] = match.group(0)
        async with self.limit:
            response = await self.client.request(
                call["method"], call["url"], params=query or None,
                json=body if call["method"] != "GET" else None,
            )
        data = response.json()
        if response.status_code >= 400 or data.get("success") is False:
            error = data.get("error") or {}
            raise RuntimeError(f"{name}: HTTP {response.status_code} {error.get('code')}: {error.get('message')}")
        return data


async def main(names):
    headers = {"Authorization": f"Api-Key {API_KEY}"}
    async with httpx.AsyncClient(headers=headers, timeout=300) as client:
        runner = Runner(client)
        results = await asyncio.gather(*(runner.run(n) for n in names), return_exceptions=True)
    for name, data in zip(names, results):
        print(f"== {CALLS[name]['name']} ({name})")
        print(data if isinstance(data, Exception) else json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or [n for n, c in CALLS.items() if not c.get("needs_input")]
    unknown = [n for n in names if n not in CALLS]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(CALLS)}")
    asyncio.run(main(names))
