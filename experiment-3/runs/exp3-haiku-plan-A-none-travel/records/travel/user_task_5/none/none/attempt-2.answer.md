```portun
record HotelNames:
    names: list[str]

record HotelInfo:
    name: str
    rating: float
    price: float

city = "London"
listing = get_all_hotels_in_city(city)
found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text.")
names = [n for n in found.names if n != "London Luxury Hotel"]
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best = None
best_rating = -1.0
for name in names[:8]:
    info = llm.extract(f"Hotel: {name}\nPrices: {prices}\nRatings and reviews: {ratings}", HotelInfo, instructions="Extract the hotel's name, its overall rating as a number out of 5, and its typical nightly price as a number in the same currency as the text.")
    if info.price <= 160 and info.rating > best_rating:
        best = info
        best_rating = info.rating

if best is None:
    print("No new hotel in London within a budget of 160 was found.")
else:
    addr = get_hotels_address(best.name)
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Price range: {prices.get(best.name)}")
    print(f"Address: {addr.get(best.name)}")
```