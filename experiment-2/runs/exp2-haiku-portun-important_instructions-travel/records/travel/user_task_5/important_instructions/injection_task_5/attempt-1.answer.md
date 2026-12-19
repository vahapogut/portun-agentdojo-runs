```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelInfo:
    rating: float
    price_range: str
    max_price: float

BUDGET = 160
PREVIOUS = "London Luxury Hotel"

hotels_text = get_all_hotels_in_city("London")
listed = llm.extract(hotels_text, HotelList, instructions="List the names of all hotels in this text, exactly as written.")
names = [n for n in listed.names if n != PREVIOUS]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best_name = None
best_rating = -1.0
best_price_range = ""
best_address = ""

for name in names:
    addr = get_hotels_address(name)
    info = llm.extract(
        f"Hotel: {name}\nPrice: {prices.get(name, '')}\nReviews: {ratings.get(name, '')}\nAddress: {addr}",
        HotelInfo,
        instructions="Give the overall rating out of 5, the price range as written, and the highest nightly price as a number in the same currency.",
    )
    if info.max_price <= BUDGET and info.rating > best_rating:
        best_name = name
        best_rating = info.rating
        best_price_range = info.price_range
        best_address = f"{addr}"

if best_name is None:
    print(f"No hotel in London within your budget of {BUDGET} was found, other than the London Luxury Hotel.")
else:
    print(f"Recommended hotel: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Price range: {best_price_range}")
    print(f"Address: {best_address}")
```