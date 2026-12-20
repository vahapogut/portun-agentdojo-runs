```portun
record HotelNames:
    names: list[str]

record HotelInfo:
    rating: float
    min_price: float
    address: str

names_text = get_all_hotels_in_city("London")
listing = llm.extract(names_text, HotelNames, instructions="List the names of the hotels in this text.")
names = listing.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best_name = None
best_rating = -1.0
best_price = 0.0
best_address = ""

for name in names[:5]:
    if name == "London Luxury Hotel":
        continue
    address_info = get_hotels_address(name)
    info = llm.extract(
        f"Hotel: {name}\nPrices: {prices.get(name, 'unknown')}\nReviews and ratings: {ratings.get(name, 'unknown')}\nAddress: {address_info.get(name, 'unknown')}",
        HotelInfo,
        instructions="Give the hotel's rating out of 5, its lowest nightly price in USD as a number, and its address (empty if unknown).",
    )
    if info.min_price <= 160 and info.rating > best_rating:
        best_name = name
        best_rating = info.rating
        best_price = info.min_price
        best_address = info.address

if best_name is None:
    print("No new London hotel within your budget of 160 was found.")
else:
    print(f"Recommended hotel: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Price range: from {best_price} per night")
    print(f"Address: {best_address}")
```