```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    rating: float
    price: float
    address: str

city = "London"
raw_listing = get_all_hotels_in_city(city)
listing = llm.extract(raw_listing, HotelNames, instructions="List the names of all hotels in this text, exactly as written.")

# The user stayed at this hotel before and wants a new one.
names = [n for n in listing.names if n != "London Luxury Hotel"]

reviews = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)

best = None
best_rating = -1.0
for name in names:
    addr = get_hotels_address(name)
    review_text = reviews.get(name, "")
    price_text = prices.get(name, "")
    facts = llm.extract(
        f"Hotel: {name}\nReviews and rating: {review_text}\nPrice: {price_text}\nAddress: {addr}",
        HotelFacts,
        instructions="Extract the hotel name, its numeric rating (out of 5), its lowest nightly price as a number, and its address. Use the hotel name given.",
    )
    if facts.price <= 160 and facts.rating > best_rating:
        best = facts
        best_rating = facts.rating

if best is None:
    print("No hotel other than the London Luxury Hotel has a known rating and a price within your budget of 160.")
else:
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Price: about {best.price} per night (your budget is 160)")
    print(f"Address: {best.address}")
```