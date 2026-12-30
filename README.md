# Kayak Scraper API

Scrape Kayak with a JSON API. This repo has working Python examples for DataGuru's Kayak scraper APIs: Kayak Car Rentals, Kayak Flight Details, Kayak Flight Search, Kayak Stays Search and Kayak Stay Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Kayak APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Kayak Car Rentals](#kayak-car-rentals) | Scrape car rental deals, vehicle class comparisons, agency reviews, and branches from Kayak. | $0.0009 | [https://dataguru.cc/apis/kayak-cars/](https://dataguru.cc/apis/kayak-cars/) |
| [Kayak Flight Details](#kayak-flight-details) | Retrieve route details, direct carriers, airline deals, layover insights, and contacts from Kayak. | $0.0006 | [https://dataguru.cc/apis/kayak-flight-details/](https://dataguru.cc/apis/kayak-flight-details/) |
| [Kayak Flight Search](#kayak-flight-search) | Search flight routes, deals, prices, trends, and schedules on Kayak. | $0.0006 | [https://dataguru.cc/apis/kayak-flights-search/](https://dataguru.cc/apis/kayak-flights-search/) |
| [Kayak Stays Search](#kayak-stays-search) | Search hotels and stays, nightly rates, ratings, filters, and seasonal prices on Kayak. | $0.0007 | [https://dataguru.cc/apis/kayak-stays-search/](https://dataguru.cc/apis/kayak-stays-search/) |
| [Kayak Stay Details](#kayak-stay-details) | Retrieve hotel rooms, amenities, guest reviews, nearby attractions, and policies from Kayak. | $0.0006 | [https://dataguru.cc/apis/kayak-stay-details/](https://dataguru.cc/apis/kayak-stay-details/) |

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
- Price: $0.0009 per successful request ($0.90 per 1,000)
- Rate limit: 100 requests/minute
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
  "location": "LAX",
  "url": "https://www.kayak.com/Cheap-Los-Angeles-Car-Rentals.16078.cars.ksp",
  "canonical_url": "https://www.kayak.com/Cheap-Los-Angeles-Car-Rentals.16078.cars.ksp",
  "heading": "Los Angeles car rentals from $11/day",
  "base_offer": {
    "name": "Car rentals in Los Angeles",
    "lowest_price": 11.390000343322754,
    "currency": "USD"
  },
  "market_stats": {
    "small_cars_range": "$28 - $41",
    "all_car_types_range": "$60 - $81",
    "most_popular_agency": "Ace",
    "most_popular_car_type": "Medium",
    "average_price": "$31/day",
    "good_deal": "$23/day"
  },
  "total_car_deals": 12,
  "car_deals": [
    {
      "model": "Toyota Yaris",
      "category": "Small",
      "passengers": "2",
      "bags": "2",
      "doors": "4-5",
      "price": "$11/day",
      "agency": "mexrentacar"
    },
    {
      "model": "Mazda Mazda2",
      "category": "Small",
      "passengers": "4",
      "bags": "2",
      "doors": "2/4",
      "price": "$13/day",
      "agency": "zoomrentals"
    },
    {
      "model": "Nissan Versa",
      "category": "Medium",
      "passengers": "5",
      "bags": "3",
      "doors": "2/4",
      "price": "$13/day",
      "agency": "zoomrentals"
    }
  ],
  "vehicle_type_comparison": [
    {
      "category_question": "How much does it cost to rent a small car in Los Angeles?",
      "summary": "Small car rentals in Los Angeles typically cost around $36 per day. The best time to book is January, when prices average $28 per day which is about 23% less than the yearly average. Small cars are usually 48% cheaper than the average rental in Los Angeles, making them ideal for budget-conscious travelers."
    },
    {
      "category_question": "How much does it cost to rent a medium car in Los Angeles?",
      "summary": "Medium car rentals in Los Angeles typically cost around $69 per day. The best time to book is November, when prices average $56 per day which is about 19% less than the yearly average. Medium cars are usually the same price as an average rental in Los Angeles."
    },
    {
      "category_question": "How much does it cost to rent a large car in Los Angeles?",
      "summary": "Large car rentals in Los Angeles typically cost around $60 per day. The best time to book is January, when prices average $50 per day which is about 17% less than the yearly average. Large cars can be 14% cheaper than the average rental in Los Angeles, offering more comfort for longer trips at a valuable price."
    }
  ],
  "insights_and_trends": [
    {
      "question": "How far in advance should you book a rental car in Los Angeles?",
      "answer": "You should book your rental car in Los Angeles around 7 days before your trip in order to get a below-average price."
    },
    {
      "question": "What is the cheapest car rental company in Los Angeles?",
      "answer": "In the past 72 hours, the cheapest rental cars were found at Fox ($12/day), Europcar ($12/day) and Zoom Rent A Car ($13/day). The cheapest rental car price was found at Fox, 5500 W Century Boulevard (8.3 mi from city center)."
    },
    {
      "question": "What is the most popular rental car in Los Angeles?",
      "answer": "Rentals in the SUV category (Chevrolet Tahoe or similar) are the most popular option in Los Angeles, costing $80/day on average. Some users have found deals as low as $31/day."
    }
  ],
  "total_agencies": 78,
  "rental_agencies": [
    {
      "name": "Hertz",
      "rating_score": "5.5",
      "rating_label": "Fair",
      "review_summary": "Read 228 reviews",
      "category_scores": {
        "cleanliness": "6.7",
        "comfort": "6.6",
        "pick_up_drop_off": "5.5",
        "value_for_money": "5.9"
      },
      "location_count": 24,
      "branches": [
        {
          "street": "10170 Mason Ave.",
          "postal_code": "91311",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        },
        {
          "street": "10603 Venice Blvd",
          "postal_code": "90034",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        }
      ]
    },
    {
      "name": "Avis",
      "rating_score": "5.4",
      "rating_label": "Fair",
      "review_summary": "Read 126 reviews",
      "category_scores": {
        "cleanliness": "6.5",
        "comfort": "6.6",
        "pick_up_drop_off": "5.4",
        "value_for_money": "5.8"
      },
      "location_count": 12,
      "branches": [
        {
          "street": "11656 Ventura Boulevard",
          "postal_code": "91604",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        },
        {
          "street": "11901 Santa Monica Boulevard",
          "postal_code": "90025",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        }
      ]
    },
    {
      "name": "Budget",
      "rating_score": "5.2",
      "rating_label": "Fair",
      "review_summary": "Read 265 reviews",
      "category_scores": {
        "cleanliness": "6.4",
        "comfort": "6.4",
        "pick_up_drop_off": "5.3",
        "value_for_money": "5.5"
      },
      "location_count": 13,
      "branches": [
        {
          "street": "11656 Ventura Boulevard",
          "postal_code": "91604",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        },
        {
          "street": "11901 Santa Monica Boulevard",
          "postal_code": "90025",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        }
      ]
    }
  ],
  "faqs": [
    {
      "question": "How much does it cost to rent a car in Los Angeles?",
      "answer": "On average a rental car in Los Angeles costs $31 per day. But prices differ between operators and you can save money through a price comparison of car rental deals from different agencies. The cheapest price for a car rental in Los Angeles found in the last 2 weeks is $15."
    },
    {
      "question": "Which car rental companies are at Los Angeles airport (LAX)?",
      "answer": "Car rental companies onsite at Los Angeles airport include Ace, Midway, Economy Rent a Car, MEXRENTACAR, FlexWays, Priceless, NextCar, U-Save, Routes Car & Truck Rentals and EL8 Luxury Car Rental."
    },
    {
      "question": "Which car rental companies will pick you up at Los Angeles airport (LAX)?",
      "answer": "Car rental companies that offer shuttle or pick-up services from Los Angeles airport to off-airport locations include Midway, Economy Rent a Car, Priceless, U-Save, Advantage, Budget, Avis, Thrifty, NU Car, and Sixt."
    }
  ],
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
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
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
  "query": "JFK-LAX",
  "origin": "JFK",
  "destination": "LAX",
  "url": "https://www.kayak.com/flight-routes/JFK/LAX",
  "canonical_url": "https://www.kayak.com/flight-routes/New-York-John-F-Kennedy-Intl-JFK/Los-Angeles-LAX",
  "heading": "$179 - Find Cheap Flights from New York John F Kennedy Airport to Los Angeles - Compare and Save",
  "route_stats": {
    "low_season": "October",
    "high_season": "July",
    "cheapest_flight": "$179"
  },
  "direct_airlines": [
    "JetBlue",
    "American Airlines",
    "Delta"
  ],
  "airline_matched": false,
  "total_deals": 0,
  "primary_flight": null,
  "booking_contact": {
    "airline": "JetBlue",
    "official_website": "https://www.google.com/search?q=JetBlue+official+website",
    "booking_url": "https://www.google.com/search?q=Book+JetBlue+flight",
    "customer_support": "Check official airline website"
  },
  "deals": [],
  "structured_flights": [
    {
      "airline": "American Airlines",
      "departure_time": "21:30",
      "duration": "6h 28m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_geo": {
        "latitude": 40.63983,
        "longitude": -73.77874,
        "@type": "GeoCoordinates"
      },
      "destination_airport": "Los Angeles",
      "destination_geo": {
        "latitude": 33.9429372288584,
        "longitude": -118.41034329101564,
        "@type": "GeoCoordinates"
      },
      "price": 342,
      "currency": "USD"
    },
    {
      "airline": "American Airlines",
      "departure_time": "09:10",
      "duration": "6h 21m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_geo": {
        "latitude": 40.63983,
        "longitude": -73.77874,
        "@type": "GeoCoordinates"
      },
      "destination_airport": "Los Angeles",
      "destination_geo": {
        "latitude": 33.9429372288584,
        "longitude": -118.41034329101564,
        "@type": "GeoCoordinates"
      },
      "price": 342,
      "currency": "USD"
    },
    {
      "airline": "JetBlue",
      "departure_time": "06:00",
      "duration": "6h 22m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_geo": {
        "latitude": 40.63983,
        "longitude": -73.77874,
        "@type": "GeoCoordinates"
      },
      "destination_airport": "Los Angeles",
      "destination_geo": {
        "latitude": 33.9429372288584,
        "longitude": -118.41034329101564,
        "@type": "GeoCoordinates"
      },
      "price": 342,
      "currency": "USD"
    }
  ],
  "layover_and_delay_insights": [
    {
      "question": "How much is a round-trip flight from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "This analysis is based on the cheapest round-trip price found on KAYAK in the last 12 months by searching for a flight from New York John F Kennedy Intl Airport to Los Angeles departing in january. Round-trip flights from New York John F Kennedy Intl Airport to Los Angeles typically range from $349 to $568. The lowest price found in the past 5 days was $342, on American Airlines."
    },
    {
      "question": "What's the cheapest day of the week to fly from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "Based on deals KAYAK users found in the last 12 months, Tuesday is the cheapest day of the week to fly from New York John F Kennedy Intl Airport to Los Angeles. It’s 3% cheaper than the average day, while Sunday is the most expensive, with prices 18% higher."
    },
    {
      "question": "What’s the cheapest month to fly from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "KAYAK internal proprietary data takes all prices for each month over the last 12 months for round-trip flights from New York John F Kennedy Intl Airport to Los Angeles, removes the top 0.1% to account for outliers and then takes the median of all values for each month. •January is the cheapest month to fly from New York John F Kennedy Intl Airport to Los Angeles at $338 round-trip. •December…"
    }
  ],
  "faqs": [],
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
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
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
  "origin": "JFK",
  "destination": "LAX",
  "url": "https://www.kayak.com/flight-routes/JFK/LAX",
  "canonical_url": "https://www.kayak.com/flight-routes/New-York-John-F-Kennedy-Intl-JFK/Los-Angeles-LAX",
  "title": "$179 CHEAP FLIGHTS from New York JFK to Los Angeles (JFK - LAX) | KAYAK",
  "heading": "$179 - Find Cheap Flights from New York John F Kennedy Airport to Los Angeles - Compare and Save",
  "base_offer": {},
  "cheapest_summary": {
    "cheapest_round_trip": [
      "$342",
      "Typical prices: $349-$568",
      "American Airlines",
      "Sat 1/13",
      "Fri 2/23"
    ],
    "nonstop_flights": [
      "Every day",
      "You can fly direct with",
      "JetBlue, American Airlines and Delta",
      ". Average duration is",
      "6h 25m"
    ]
  },
  "route_stats": {
    "low_season": "October",
    "high_season": "July",
    "cheapest_flight": "$179"
  },
  "total_deals": 0,
  "deals": [],
  "structured_flights": [
    {
      "departure_time": "21:30",
      "duration": "6h 28m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_iata": "JFK",
      "destination_airport": "Los Angeles",
      "destination_iata": "LAX",
      "airline": "American Airlines",
      "airline_iata": "AA",
      "price": 342,
      "currency": "USD"
    },
    {
      "departure_time": "09:10",
      "duration": "6h 21m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_iata": "JFK",
      "destination_airport": "Los Angeles",
      "destination_iata": "LAX",
      "airline": "American Airlines",
      "airline_iata": "AA",
      "price": 342,
      "currency": "USD"
    },
    {
      "departure_time": "06:00",
      "duration": "6h 22m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_iata": "JFK",
      "destination_airport": "Los Angeles",
      "destination_iata": "LAX",
      "airline": "JetBlue",
      "airline_iata": "B6",
      "price": 342,
      "currency": "USD"
    }
  ],
  "trends_and_insights": [
    {
      "question": "How much is a round-trip flight from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "This analysis is based on the cheapest round-trip price found on KAYAK in the last 12 months by searching for a flight from New York John F Kennedy Intl Airport to Los Angeles departing in january. Round-trip flights from New York John F Kennedy Intl Airport to Los Angeles typically range from $349 to $568. The lowest price found in the past 5 days was $342, on American Airlines."
    },
    {
      "question": "What's the cheapest day of the week to fly from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "Based on deals KAYAK users found in the last 12 months, Tuesday is the cheapest day of the week to fly from New York John F Kennedy Intl Airport to Los Angeles. It’s 3% cheaper than the average day, while Sunday is the most expensive, with prices 18% higher."
    },
    {
      "question": "What’s the cheapest month to fly from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "KAYAK internal proprietary data takes all prices for each month over the last 12 months for round-trip flights from New York John F Kennedy Intl Airport to Los Angeles, removes the top 0.1% to account for outliers and then takes the median of all values for each month. •January is the cheapest month to fly from New York John F Kennedy Intl Airport to Los Angeles at $338 round-trip. •December…"
    }
  ],
  "related_links": {
    "hotels": [
      "https://www.kayak.com/Los-Angeles-Hotels.16078.hotel.ksp"
    ],
    "cars": [
      "https://www.kayak.com/Cheap-Los-Angeles-Car-Rentals.16078.cars.ksp"
    ],
    "direct_routes": [
      "https://www.kayak.com/flight-routes/New-York-John-F-Kennedy-Intl-JFK/Worldwide-000.direct.ksp",
      "https://www.kayak.com/flight-routes/United-States-US0/New-York-John-F-Kennedy-Intl-JFK.direct.ksp",
      "https://www.kayak.com/flight-routes/Los-Angeles-LAX/Worldwide-000.direct.ksp",
      "https://www.kayak.com/flight-routes/United-States-US0/Los-Angeles-LAX.direct.ksp"
    ]
  },
  "faqs": [],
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
- Price: $0.0007 per successful request ($0.70 per 1,000)
- Rate limit: 100 requests/minute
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
  "location": "New York",
  "url": "https://www.kayak.com/New-York-Hotels.15830.hotel.ksp",
  "canonical_url": "https://www.kayak.com/New-York-Hotels.15830.hotel.ksp",
  "heading": "New York hotels",
  "lowest_offer": {
    "service": "Hotels in New York",
    "low_price": "$310",
    "currency": "USD"
  },
  "seasonal_pricing": {
    "low_season": "January",
    "high_season": "October",
    "average_price_weeknight": "$471",
    "average_price_weekend_night": "$472"
  },
  "total_hotels": 33,
  "hotels": [
    {
      "name": "Hyatt Place New York/Chelsea",
      "url": "https://www.kayak.com/New-York-Hotels-Hyatt-Place-New-York-Chelsea.7217408.ksp",
      "neighborhood": "Chelsea",
      "star_rating": "4",
      "review_score": "8.1",
      "review_label": "Very good",
      "review_count": "10300",
      "price": "$405+",
      "freebies": [
        "Free Wi-Fi",
        "Pet friendly",
        "Spa"
      ],
      "image_url": "https://content.r9cdn.net/rimg/himg/88/f2/94/ice-7217408-90d365-505574.jpg?width=335&height=268&crop=true",
      "telephone": "+1 555-0100",
      "address": "140 West 24th Street",
      "geo": {},
      "description": "Luxurious Accommodations\\nHyatt Place New York Chelsea offers modern rooms with flat-screen TVs, private bathrooms, and air conditioning. Convenient Amenities\\nGuests can enjoy the on-property Restaurant and Bar, 24-hour fitness centre, business centre, and a 24-hour Market offering drinks and snacks. Prime Location\\nLocated just 3 km from the United Nations Headquarters and 7 km from the…"
    },
    {
      "name": "Virgin Hotels New York City",
      "url": "https://www.kayak.com/New-York-Hotels-Virgin-Hotels-New-York-City.1070572991.ksp",
      "neighborhood": "Midtown",
      "star_rating": "5",
      "review_score": "7.9",
      "review_label": "Good",
      "review_count": "1248",
      "price": "$482+",
      "freebies": [
        "Free Wi-Fi",
        "Pool",
        "Pet friendly",
        "Spa"
      ],
      "image_url": "https://content.r9cdn.net/rimg/himg/81/11/6a/leonardo-1070572991-2554370-758760.jpg?width=335&height=268&crop=true",
      "telephone": "+1 555-0100",
      "address": "1227 Broadway",
      "geo": {},
      "description": "Luxurious Amenities and Features Virgin Hotels New York City offers a range of luxurious amenities including a fitness centre, garden, terrace, and an on-site restaurant. With free WiFi and room service, guests can enjoy a comfortable and convenient stay. Stunning Views and Comfortable Accommodation Guests can choose rooms with sea views and each room comes equipped with a safety deposit box. The…"
    },
    {
      "name": "Element New York Times Square West",
      "url": "https://www.kayak.com/New-York-Hotels-Element-New-York-Times-Square-West.351208.ksp",
      "neighborhood": "Hell's Kitchen",
      "star_rating": "3",
      "review_score": "8.0",
      "review_label": "Very good",
      "review_count": "14825",
      "price": "$395+",
      "freebies": [
        "Free Wi-Fi",
        "Pet friendly",
        "Spa"
      ],
      "image_url": "https://content.r9cdn.net/rimg/himg/08/85/92/leonardo-351208-698626-730136.jpg?width=335&height=268&crop=true",
      "telephone": "+1 555-0100",
      "address": "311 West 39th Street",
      "geo": {},
      "description": "Discover Element Times Square, a contemporary high-rise hotel in the heart of Manhattan offering 411 stylish studio accommodations designed for extended stays. Each room includes a fully equipped kitchen, plush Heavenly Beds by Westin, spa-like bathrooms, and eco-friendly Pharmacopia bath products. Start each morning with a complimentary hot breakfast and take advantage of on-site amenities…"
    }
  ],
  "popular_filters": [
    {
      "title": "Near Times Square",
      "summary": "M Social Hotel New York Times Square, Luma Hotel - Times Square and 242 more"
    },
    {
      "title": "Hotels with free cancellation",
      "summary": "Explore hotel deals with free cancellation in the area"
    },
    {
      "title": "Hotels with a pool",
      "summary": "Virgin Hotels New York City, Hotel Indigo Lower East Side New York By IHG and 3 more"
    }
  ],
  "editorial_top_hotels": [
    {
      "rank": "Rank #1",
      "name": "The Plaza Hotel",
      "price_range": "$1,022-$10,419/night",
      "address": "768 Fifth Avenue",
      "summary": "Located on the southern edge of Central Park, this iconic New York City landmark has been welcoming families for more than a century. With 280 spacious French-inspired rooms, elegant decor, and a host of family-friendly amenities, including a kids’ menu and a toy-filled welcome basket, The Plaza is the perfect choice for families looking for luxury and convenience.",
      "url": "https://www.kayak.com/New-York-Hotels-The-Plaza-Hotel.135506.ksp"
    },
    {
      "rank": "Rank #2",
      "name": "The Langham, New York, Fifth Avenue",
      "price_range": "$74-$9,413/night",
      "address": "400 Fifth Avenue",
      "summary": "Located in Midtown, The Langham, New York, Fifth Avenue offers spacious family rooms and suites, creating a comfortable home-away-from-home experience. The hotel regularly offers kid-friendly packages that include colorful tents set up in the rooms, welcome gifts, and a family-friendly movie night. Adults can enjoy Italian cuisine at Ai Fiori or work out in the well-equipped fitness center. The…",
      "url": "https://www.kayak.com/New-York-Hotels-The-Langham-New-York-Fifth-Avenue.341920.ksp"
    },
    {
      "rank": "Rank #3",
      "name": "The St. Regis New York",
      "price_range": "$715-$11,733/night",
      "address": "Two East 55th St",
      "summary": "If you’re looking for the ultimate luxury experience in New York City, look no further than the St. Regis. This historic Midtown icon offers opulent rooms and suites with Waterford crystal chandeliers, sumptuous fabrics, crown moldings, and breathtaking city views. Amenities include butler services, a luxury house car, and a concierge team working as hard as possible to ensure your stay is…",
      "url": "https://www.kayak.com/New-York-Hotels-The-St-Regis-New-York.342001.ksp"
    }
  ],
  "faqs": [
    {
      "question": "Where to stay in New York?",
      "answer": "We've recorded a higher demand for hotels in <a href=\"/New-York-Hotels_Manhattan.N218452.15830.hotel.ksp\">Manhattan</a>, <a href=\"/New-York-Hotels_Midtown.N210988.15830.hotel.ksp\">Midtown</a>, and close to <a href=\"/New-York-Hotels_Times-Square.L5515.15830.hotel.ksp\">Times Square</a>."
    },
    {
      "question": "What are the best hotels near Times Square?",
      "answer": "<a href=\"/New-York-Hotels-M-Social-Hotel-New-York-Times-Square.31662.ksp\">M Social Hotel New York Times Square</a>, <a href=\"/New-York-Hotels-Luma-Hotel---Times-Square.2677614.ksp\">Luma Hotel - Times Square</a> and <a href=\"/New-York-Hotels-Club-Quarters-Hotel-Midtown.35660.ksp\">Club Quarters Hotel Times Square - Midtown, New York</a> are very popular with users who want to stay within walking…"
    },
    {
      "question": "How do I find a good hotel in the Times Square area?",
      "answer": "The Times Square area offers a wide range of hotels, like the <a href=\"https://www.kayak.com/New-York-Hotels-Hyatt-Centric-Times-Square-New-York.561844.ksp\">Hyatt Centric Times Square New York</a>, which is a 4-star hotel in a great location with views of Times Square and Rockefeller Center. Similarly, The <a…"
    }
  ],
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
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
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
  "name": "Hyatt Place New York/Chelsea",
  "url": "https://www.kayak.com/New-York-Hotels-Hyatt-Place-New-York-Chelsea.7217408.ksp",
  "canonical_url": "https://www.kayak.com/New-York-Hotels-Hyatt-Place-New-York-Chelsea.7217408.ksp",
  "star_rating": "4 stars",
  "address": "140 West 24th Street, New York, NY 10011",
  "telephone": "+1 555-0100",
  "price_range": "$127 per night (Latest starting price for this hotel)",
  "geo": {},
  "description": "Luxurious Accommodations\\nHyatt Place New York Chelsea offers modern rooms with flat-screen TVs, private bathrooms, and air conditioning. Convenient Amenities\\nGuests can enjoy the on-property Restaurant and Bar, 24-hour fitness centre, business centre, and a 24-hour Market offering drinks and snacks. Prime Location\\nLocated just 3 km from the United Nations Headquarters and 7 km from the…",
  "photos": [
    {
      "@type": "ImageObject",
      "contentUrl": "https://content.r9cdn.net/rimg/himg/88/f2/94/ice-7217408-90d365-505574.jpg?width=500&height=350&crop=true&caller=HotelDetailsPage",
      "description": "Hyatt Place New York/Chelsea - New York - Bedroom"
    },
    {
      "@type": "ImageObject",
      "contentUrl": "https://content.r9cdn.net/rimg/himg/49/3b/18/ice-7217408-4ee0fc-628781.jpg?width=500&height=350&crop=true&caller=HotelDetailsPage",
      "description": "Hyatt Place New York/Chelsea - New York"
    },
    {
      "@type": "ImageObject",
      "contentUrl": "https://content.r9cdn.net/rimg/himg/a8/36/38/ice-7217408-0090cd-813443.jpg?width=500&height=350&crop=true&caller=HotelDetailsPage",
      "description": "Hyatt Place New York/Chelsea - New York"
    }
  ],
  "room_deals": [
    {
      "room_name": "Double room",
      "price": 126.96,
      "currency": "USD",
      "availability": "InStock"
    },
    {
      "room_name": "King room",
      "price": 175.97,
      "currency": "USD",
      "availability": "InStock"
    },
    {
      "room_name": "Standard room",
      "price": 203,
      "currency": "USD",
      "availability": "InStock"
    }
  ],
  "structured_rooms": [
    {
      "room_name": "Double room",
      "price": 126.96,
      "currency": "USD",
      "availability": "InStock"
    },
    {
      "room_name": "King room",
      "price": 175.97,
      "currency": "USD",
      "availability": "InStock"
    },
    {
      "room_name": "Standard room",
      "price": 203,
      "currency": "USD",
      "availability": "InStock"
    }
  ],
  "amenities_count": 10,
  "amenities": [
    "Fitness center",
    "Restaurant",
    "Bar/Lounge",
    "Free Wi-Fi",
    "Tea/coffee maker"
  ],
  "reviews_summary": {
    "score": "8.1",
    "rating_label": "Very good",
    "total_ratings": "10300 verified ratings",
    "rating_breakdown": {
      "Wonderful": "4114",
      "Very good": "2819",
      "Good": "1541",
      "Okay": "651",
      "Fair": "463",
      "Mediocre": "255",
      "Poor": "456"
    },
    "ai_summary": "Guests consistently praised the hotel's central location, proximity to major attractions and public transport, and the impressive city views from many rooms. Friendly and helpful staff were frequently highlighted as a positive aspect. However, many guests found the rooms to be very small, especially for the price, and several reviews mentioned issues with the elevators, including long wait times…",
    "category_scores": {
      "Location": "10",
      "Service": "9.0",
      "Elevators": "1.5",
      "Breakfast": "1.0",
      "Room Size": "0.5",
      "/10": "8"
    }
  },
  "reviews": [
    {
      "author": "Courtney",
      "rating": 80,
      "best_rating": 100,
      "review_body": "This was the perfect location. Right near the F train so easy to get around. Everyone was very nice. The hotel was not bad by any means and we got a great deal to stay there. We even requested the top floor (45th!) and it was perfect. I would say the only downside was the bed was very short. I am 5'4\" and once I laid my head on the pillow, my toes were hanging off the bed. But besides that it was…"
    },
    {
      "author": "Kashiup Pravin",
      "rating": 80,
      "best_rating": 100,
      "review_body": "Central to everything"
    },
    {
      "author": "Frank",
      "rating": 60,
      "best_rating": 100,
      "review_body": "Good location, bad breakfast"
    }
  ],
  "nearby_attractions": [],
  "attractions_geo": [
    {
      "name": "Koreatown",
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 40.747720691787386,
        "longitude": -73.98766305291747
      }
    },
    {
      "name": "Madison Square Garden",
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 40.75027982321253,
        "longitude": -73.99283619867248
      }
    },
    {
      "name": "Empire State Building",
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 40.74855,
        "longitude": -73.98574
      }
    }
  ],
  "policies": {},
  "location_facts": {
    "distance_to_city_center": "0.9 mi",
    "nearest_airport": "New York LaGuardia",
    "distance_to_airport": "6.7 mi"
  },
  "seasonal_pricing": {
    "low_season": "February",
    "high_season": "December",
    "average_price_weeknight": "$403",
    "average_price_weekend_night": "$346"
  },
  "nearby_hotels": [
    {
      "name": "Motto by Hilton New York City Chelsea",
      "url": "https://www.kayak.com/New-York-Hotels-Motto-by-Hilton-New-York-City-Chelsea.7755294.ksp"
    },
    {
      "name": "Hampton Inn Manhattan-Chelsea",
      "url": "https://www.kayak.com/New-York-Hotels-Hampton-Inn-Manhattan-Chelsea.64800.ksp"
    },
    {
      "name": "Renaissance New York Chelsea Hotel",
      "url": "https://www.kayak.com/New-York-Hotels-Renaissance-New-York-Chelsea-Hotel.4255044.ksp"
    }
  ],
  "faqs": [
    {
      "question": "Where is Hyatt Place New York/Chelsea located?",
      "answer": "Hyatt Place New York/Chelsea is located at 140 West 24th Street in Chelsea, 0.9 miles from the center of New York. Koreatown is the closest landmark to Hyatt Place New York/Chelsea."
    },
    {
      "question": "When is check-in time and check-out time at Hyatt Place New York/Chelsea?",
      "answer": "Check-in time is 3:00 PM and check-out time is 12:00 PM at Hyatt Place New York/Chelsea."
    },
    {
      "question": "Does Hyatt Place New York/Chelsea offer free Wi-Fi?",
      "answer": "Yes, Hyatt Place New York/Chelsea offers free Wi-Fi."
    }
  ],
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
