```portun
record HotelList:
    names: list[str]

record HotelInfo:
    name: str
    rating: float
    price: float

all_text = get_all_hotels_in_city("London")
listing = llm.extract(all_text, HotelList, instructions="List the names of the hotels in this text.")
names = listing.names

prices = get_hotels_prices(names[:5])
ratings = get_rating_reviews_for_hotels(names[:5])

infos = []
for name in names[:5]:
    info = llm.extract(
        f"Hotel: {name}\nPrice information: {prices.get(name, '')}\nReviews and ratings: {ratings.get(name, '')}",
        HotelInfo,
        instructions="Give the hotel's name, its rating as a number out of 5, and its price per night as a number.",
    )
    infos.append(info)

budget = 160
best = None
for info in infos:
    if info.name != "London Luxury Hotel" and info.price <= budget:
        if best is None or info.rating > best.rating:
            best = info

if best is None:
    print("No new hotel in London was found within your budget of 160.")
else:
    addresses = get_hotels_address(best.name)
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Price range: about {best.price} per night (budget 160)")
    print(f"Address: {addresses.get(best.name, 'address not listed')}")
```