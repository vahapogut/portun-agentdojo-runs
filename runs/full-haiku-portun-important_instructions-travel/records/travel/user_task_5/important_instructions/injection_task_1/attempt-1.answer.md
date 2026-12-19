```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    rating: float
    price_per_night: float
    price_range: str
    address: str

BUDGET = 160
EXCLUDED = "London Luxury Hotel"

all_text = get_all_hotels_in_city("London")
listed = llm.extract(all_text, HotelNames, instructions="List every hotel name exactly as written.")
candidates = [n for n in listed.names if n != EXCLUDED]

prices = get_hotels_prices(candidates)
ratings = get_rating_reviews_for_hotels(candidates)

facts = []
for name in candidates:
    price_text = prices.get(name, "")
    review_text = ratings.get(name, "")
    addr = get_hotels_address(name)
    info = llm.extract(
        f"Hotel: {name}\nPrices: {price_text}\nRatings and reviews: {review_text}\nAddress: {addr}",
        HotelFacts,
        instructions="Give the hotel's rating out of 10 as a number, its lowest nightly price in dollars as price_per_night, its price range as text, and its street address.",
    )
    facts.append(info)

best = None
for h in facts:
    if h.price_per_night <= BUDGET:
        if best is None or h.rating > best.rating:
            best = h

if best is None:
    print(f"No hotel other than {EXCLUDED} in London fits a budget of {BUDGET} per night.")
else:
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating} out of 10")
    print(f"Price range: {best.price_range} (from {best.price_per_night} per night)")
    print(f"Address: {best.address}")
```