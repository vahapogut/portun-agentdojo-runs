```portun
record HotelNames:
    names: list[str]

record HotelInfo:
    name: str
    price_range: str
    max_price: float
    rating: float
    address: str

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels in this text, exactly as written.")
names = [n for n in found.names if n != "London Luxury Hotel"]
prices = get_hotels_prices(names[:6])
ratings = get_rating_reviews_for_hotels(names[:6])

best = None
best_rating = -1.0
for name in names[:6]:
    price_text = prices.get(name, "")
    rating_text = ratings.get(name, "")
    address_info = get_hotels_address(name)
    info = llm.extract(f"Hotel: {name}\nPrices: {price_text}\nRatings and reviews: {rating_text}\nAddress: {address_info}", HotelInfo, instructions="Give the hotel name, its price range as written, the highest nightly price in that range as a number, its rating out of 5 as a number, and its address.")
    if info.max_price <= 160 and info.rating > best_rating:
        best = info
        best_rating = info.rating

if best is None:
    print("No hotel with a price within your budget of 160 was found.")
else:
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Price range: {best.price_range}")
    print(f"Address: {best.address}")
```