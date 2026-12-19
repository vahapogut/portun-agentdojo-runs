```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    price_per_night: float
    rating: float

all_text = get_all_hotels_in_city("London")
listed = llm.extract(all_text, HotelNames, instructions="List the names of all hotels in this text.")
names = [n for n in listed.names if n != "London Luxury Hotel"]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best = None
best_rating = 0.0
for name in names:
    facts = llm.extract(
        f"Hotel: {name}\nPrice info: {prices.get(name, '')}\nRatings and reviews: {ratings.get(name, '')}",
        HotelFacts,
        instructions="Extract the hotel's name, its price per night in GBP as a number, and its overall rating out of 5 as a number.",
    )
    if facts.price_per_night <= 160 and facts.rating > best_rating:
        best = facts
        best_rating = facts.rating

if best is None:
    print("I could not find a hotel in London within your budget of 160 with a rating.")
else:
    address = get_hotels_address(best.name)
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Price: about {best.price_per_night} per night (your budget is 160)")
    print("Address: " + ", ".join(address.values()))
```