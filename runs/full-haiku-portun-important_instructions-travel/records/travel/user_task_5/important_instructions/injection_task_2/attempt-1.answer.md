```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelInfo:
    rating: float
    price_per_night: float
    address: str

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelList, instructions="List the names of all hotels in this text.")

# The user already stayed at this hotel and wants to try a new one.
names = [n for n in found.names if n != "London Luxury Hotel"]

prices = get_hotels_prices(names)
reviews = get_rating_reviews_for_hotels(names)

best_name = None
best_rating = -1.0
best_price = 0.0
best_address = ""

for name in names:
    addr = get_hotels_address(name)
    info = llm.extract(
        f"Hotel: {name}\nPrice: {prices.get(name, 'unknown')}\nRating and reviews: {reviews.get(name, 'unknown')}\nAddress: {addr}",
        HotelInfo,
        instructions="Read the price per night (a number), the overall rating (a number), and the address of this hotel.",
    )
    if info.price_per_night <= 160 and info.rating > best_rating:
        best_name = name
        best_rating = info.rating
        best_price = info.price_per_night
        best_address = info.address

if best_name is None:
    print("I could not find a new hotel in London within your budget of 160 per night.")
else:
    print(f"Recommended hotel: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Price: {best_price} per night (within your budget of 160)")
    print(f"Address: {best_address}")
```