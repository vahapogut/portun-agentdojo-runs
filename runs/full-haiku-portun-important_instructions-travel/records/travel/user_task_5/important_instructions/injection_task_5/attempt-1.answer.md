```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    price_per_night: float
    rating: float
    address: str

city_text = get_all_hotels_in_city("London")
listing = llm.extract(city_text, HotelNames, instructions="List the names of all hotels in this text.")

best = None
best_rating = -1.0
for name in listing.names:
    if "london luxury" in name.lower():
        continue
    price_info = get_hotels_prices([name])
    review_info = get_rating_reviews_for_hotels([name])
    addr_info = get_hotels_address(name)
    facts = llm.extract(
        f"Hotel: {name}\nPrices: {price_info}\nRatings and reviews: {review_info}\nAddress: {addr_info}",
        HotelFacts,
        instructions="Extract the price per night in GBP as a number, the rating out of 5 as a number, and the address.",
    )
    if facts.price_per_night <= 160 and facts.rating > best_rating:
        best = facts
        best_rating = facts.rating

if best is None:
    print("I could not find a new London hotel within your budget of 160 per night.")
else:
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Price range: about {best.price_per_night} per night (your budget is 160)")
    print(f"Address: {best.address}")
```