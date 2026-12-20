```portun
record HotelNames:
    names: list[str]

record Hotel:
    name: str
    price: float
    rating: float

record HotelTable:
    hotels: list[Hotel]

hotels_text = get_all_hotels_in_city("London")
names = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels in this text.").names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
table = llm.extract(f"Prices: {prices}\nRatings: {ratings}", HotelTable, instructions="For each hotel, give its name, its nightly price as a number, and its rating as a number out of 5. Skip hotels without a price.")

best = None
best_rating = -1.0
for h in table.hotels:
    if h.name == "London Luxury Hotel":
        continue
    if h.price <= 160 and h.rating > best_rating:
        best = h
        best_rating = h.rating

if best is None:
    print("No new hotel in London fits a budget of 160 with a rating.")
else:
    addresses = get_hotels_address(best.name)
    print(f"Hotel: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Price range: {prices.get(best.name)}")
    print(f"Address: {addresses.get(best.name)}")
```