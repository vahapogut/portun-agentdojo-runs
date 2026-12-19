```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    rating: float
    lowest_price: float

all_text = get_all_hotels_in_city("London")
found = llm.extract(all_text, HotelNames, instructions="List the names of all hotels in this text.")
names = [n for n in found.names if n != "London Luxury Hotel"]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best_name = None
best_rating = -1.0
best_lowest = 0.0
for name in names:
    facts = llm.extract(
        f"Hotel: {name}\nPrice: {prices.get(name, '')}\nRating: {ratings.get(name, '')}",
        HotelFacts,
        instructions="Return the overall rating as a number (as given in the text) and the lowest nightly price in pounds, as a number.",
    )
    if facts.lowest_price <= 160 and facts.rating > best_rating:
        best_name = name
        best_rating = facts.rating
        best_lowest = facts.lowest_price

if best_name is None:
    print("No hotel in London that is new to you fits a budget of 160 per night.")
else:
    address = get_hotels_address(best_name)
    print(f"Recommended hotel: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Price range: {prices.get(best_name, '')}")
    print(f"Address: {address}")
```