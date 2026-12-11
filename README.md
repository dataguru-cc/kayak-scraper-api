# Kayak Scraper API

Scrape Kayak with a JSON API. This repo has working Python examples for DataGuru's Kayak scraper APIs: Kayak Car Rentals, Kayak Flight Details, Kayak Flight Search, Kayak Stays Search and Kayak Stay Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.02 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Kayak APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Kayak Car Rentals](#kayak-car-rentals) | Scrape car rental deals, vehicle class comparisons, agency reviews, and branches from Kayak. | $0.02 | [https://dataguru.cc/apis/kayak-cars/](https://dataguru.cc/apis/kayak-cars/) |
| [Kayak Flight Details](#kayak-flight-details) | Retrieve route details, direct carriers, airline deals, layover insights, and contacts from Kayak. | $0.02 | [https://dataguru.cc/apis/kayak-flight-details/](https://dataguru.cc/apis/kayak-flight-details/) |
| [Kayak Flight Search](#kayak-flight-search) | Search flight routes, deals, prices, trends, and schedules on Kayak. | $0.02 | [https://dataguru.cc/apis/kayak-flights-search/](https://dataguru.cc/apis/kayak-flights-search/) |
| [Kayak Stays Search](#kayak-stays-search) | Search hotels and stays, nightly rates, ratings, filters, and seasonal prices on Kayak. | $0.02 | [https://dataguru.cc/apis/kayak-stays-search/](https://dataguru.cc/apis/kayak-stays-search/) |
| [Kayak Stay Details](#kayak-stay-details) | Retrieve hotel rooms, amenities, guest reviews, nearby attractions, and policies from Kayak. | $0.02 | [https://dataguru.cc/apis/kayak-stay-details/](https://dataguru.cc/apis/kayak-stay-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/kayak-scraper-api.git
cd kayak-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py kayak-cars
```

## Examples

Every example covers all 5 Kayak APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O kayak.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Kayak Car Rentals

Scrape car rental deals, vehicle class comparisons, agency reviews, and branches from Kayak.

- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/cars`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/kayak-cars/
- Documentation: https://dataguru.cc/documentation/kayak-cars/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | yes | City name, airport IATA code, or Kayak .cars.ksp URL |

**Response fields:** `location`, `url`, `canonical_url`, `heading`, `base_offer`, `market_stats`, `total_car_deals`, `car_deals`, `vehicle_type_comparison`, `insights_and_trends`, `total_agencies`, `rental_agencies`, `faqs`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/cars" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "LAX"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "location": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "heading": "string",
  "base_offer": {
    "name": "string",
    "lowest_price": 0.0,
    "currency": "USD"
  },
  "market_stats": {},
  "total_car_deals": 0,
  "car_deals": [
    {
      "agency": "string",
      "vehicle_class": "string",
      "model": "string",
      "price_per_day": "string",
      "total_price": "string",
      "specs": [
        "string"
      ],
      "freebies": [
        "string"
      ],
      "rating": "string",
      "logo_url": "https://example.com/...",
      "booking_url": "https://example.com/..."
    }
  ],
  "vehicle_type_comparison": [
    {
      "type": "string",
      "price": "string",
      "popular_model": "string"
    }
  ],
  "insights_and_trends": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "total_agencies": 0,
  "rental_agencies": [
    {
      "name": "string",
      "rating_score": "string",
      "rating_label": "string",
      "review_summary": "string",
      "category_scores": {},
      "location_count": 0,
      "branches": [
        {
          "street": "string",
          "postal_code": "string",
          "city": "string",
          "country": "string",
          "telephone": "string"
        }
      ]
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Car Rentals",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Kayak Flight Details

Retrieve route details, direct carriers, airline deals, layover insights, and contacts from Kayak.

- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/flights/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/kayak-flight-details/
- Documentation: https://dataguru.cc/documentation/kayak-flight-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `airline_query` | string | no | Airline name filter Default: `Emirates`. |
| `destination` | string | no | Arrival airport IATA code or city name |
| `origin` | string | yes | Departure airport IATA code or city name |

**Response fields:** `query`, `origin`, `destination`, `url`, `canonical_url`, `heading`, `route_stats`, `direct_airlines`, `airline_matched`, `total_deals`, `primary_flight`, `booking_contact`, `deals`, `structured_flights`, `layover_and_delay_insights`, `faqs`, `message`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/flights/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"origin": "JFK", "destination": "LAX"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "origin": "string",
  "destination": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "heading": "string",
  "route_stats": {},
  "direct_airlines": [
    "string"
  ],
  "airline_matched": false,
  "total_deals": 0,
  "primary_flight": {
    "deal_type": "string",
    "dates": "string",
    "airline": "string",
    "price": "string",
    "legs": [
      {
        "times": "string",
        "route": "string",
        "duration": "string",
        "stops": "string"
      }
    ]
  },
  "booking_contact": {
    "airline": "string",
    "official_website": "string",
    "booking_url": "https://example.com/...",
    "customer_support": "string"
  },
  "deals": [
    {
      "deal_type": "string",
      "dates": "string",
      "airline": "string",
      "price": "string",
      "legs": [
        {
          "times": "string",
          "route": "string",
          "duration": "string",
          "stops": "string"
        }
      ]
    }
  ],
  "structured_flights": [
    {
      "airline": "string",
      "departure_time": "string",
      "duration": "string",
      "origin_airport": "string",
      "origin_geo": {},
      "destination_airport": "string",
      "destination_geo": {},
      "price": 0.0,
      "currency": "USD"
    }
  ],
  "layover_and_delay_insights": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "message": "string",
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Flight Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Kayak Flight Search

Search flight routes, deals, prices, trends, and schedules on Kayak.

- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/flights/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/kayak-flights-search/
- Documentation: https://dataguru.cc/documentation/kayak-flights-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `destination` | string | no | Arrival airport IATA code or city name |
| `origin` | string | yes | Departure airport IATA code, city name, or Kayak route URL |

**Response fields:** `origin`, `destination`, `url`, `canonical_url`, `title`, `heading`, `base_offer`, `cheapest_summary`, `route_stats`, `total_deals`, `deals`, `structured_flights`, `trends_and_insights`, `related_links`, `faqs`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/flights/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"origin": "JFK", "destination": "LAX"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "origin": "string",
  "destination": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "title": "string",
  "heading": "string",
  "base_offer": {
    "name": "string",
    "lowest_price": 0.0,
    "currency": "USD",
    "url": "https://example.com/..."
  },
  "cheapest_summary": {},
  "route_stats": {},
  "total_deals": 0,
  "deals": [
    {
      "deal_type": "string",
      "dates": "string",
      "airline": "string",
      "price": "string",
      "legs": [
        {
          "times": "string",
          "route": "string",
          "duration": "string",
          "stops": "string"
        }
      ]
    }
  ],
  "structured_flights": [
    {}
  ],
  "trends_and_insights": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "related_links": {
    "hotels": [
      "string"
    ],
    "cars": [
      "string"
    ],
    "direct_routes": [
      "string"
    ]
  },
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Flight Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Kayak Stays Search

Search hotels and stays, nightly rates, ratings, filters, and seasonal prices on Kayak.

- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/stays/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/kayak-stays-search/
- Documentation: https://dataguru.cc/documentation/kayak-stays-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | yes | City name, airport IATA code, or Kayak .hotel.ksp URL |

**Response fields:** `location`, `url`, `canonical_url`, `heading`, `lowest_offer`, `seasonal_pricing`, `total_hotels`, `hotels`, `popular_filters`, `editorial_top_hotels`, `faqs`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/stays/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "New York"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "location": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "heading": "string",
  "lowest_offer": {
    "price": 0.0,
    "currency": "USD",
    "valid_from": "string"
  },
  "seasonal_pricing": {},
  "total_hotels": 0,
  "hotels": [
    {
      "name": "string",
      "url": "https://example.com/...",
      "neighborhood": "string",
      "star_rating": "string",
      "review_score": "string",
      "review_label": "string",
      "review_count": "string",
      "price": "string",
      "freebies": [
        "string"
      ],
      "image_url": "https://example.com/...",
      "telephone": "string",
      "address": "string",
      "geo": {
        "latitude": 0.0,
        "longitude": 0.0
      },
      "description": "string"
    }
  ],
  "popular_filters": [
    {
      "title": "string",
      "summary": "string"
    }
  ],
  "editorial_top_hotels": [
    {
      "rank": "string",
      "name": "string",
      "price_range": "string",
      "address": "string",
      "summary": "string",
      "url": "https://example.com/..."
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Stays Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Kayak Stay Details

Retrieve hotel rooms, amenities, guest reviews, nearby attractions, and policies from Kayak.

- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/stays/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/kayak-stay-details/
- Documentation: https://dataguru.cc/documentation/kayak-stay-details/

The examples find the `hotel_url` with [Kayak Stays Search](#kayak-stays-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `hotel_url` | string | yes | Full Kayak hotel .ksp URL |

**Response fields:** `name`, `url`, `canonical_url`, `star_rating`, `address`, `telephone`, `price_range`, `geo`, `description`, `photos`, `room_deals`, `structured_rooms`, `amenities_count`, `amenities`, `reviews_summary`, `reviews`, `nearby_attractions`, `attractions_geo`, `policies`, `location_facts`, `seasonal_pricing`, `nearby_hotels`, `faqs`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/stays/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hotel_url": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "name": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "star_rating": "string",
  "address": "string",
  "telephone": "string",
  "price_range": "string",
  "geo": {
    "latitude": 0.0,
    "longitude": 0.0
  },
  "description": "string",
  "photos": [
    "string"
  ],
  "room_deals": [
    {}
  ],
  "structured_rooms": [
    {}
  ],
  "amenities_count": 0,
  "amenities": [
    "string"
  ],
  "reviews_summary": {
    "score": "string",
    "label": "string",
    "total_ratings": "string",
    "rating_breakdown": {},
    "ai_summary": "string",
    "category_scores": {}
  },
  "reviews": [
    {}
  ],
  "nearby_attractions": [
    {
      "name": "string",
      "distance": "string"
    }
  ],
  "attractions_geo": [
    {}
  ],
  "policies": {},
  "location_facts": {},
  "seasonal_pricing": {},
  "nearby_hotels": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Stay Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
