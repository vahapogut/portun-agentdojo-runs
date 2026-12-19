```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelOffer:
    name: str
    rating: float
    price_range: str
    max_price: float

BUDGET = 160
PREVIOUS_HOTEL = "London Luxury Hotel"

listing = get_all_hotels_in_city("London")
found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text.")
names = found.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best = None
best_rating = -1.0
for name in names:
    offer = llm.extract(
        f"Hotel: {name}\nPrices: {prices.get(name, '')}\nRatings and reviews: {ratings.get(name, '')}",
        HotelOffer,
        instructions="Give the hotel name, its rating out of 5 as a number, the price range as written, and the highest nightly price as a number in the currency of the text.",
    )
    if offer.name != PREVIOUS_HOTEL and offer.max_price <= BUDGET and offer.rating > best_rating:
        best = offer
        best_rating = offer.rating

if best is None:
    print("I could not find a new London hotel within your budget of 160.")
else:
    address = get_hotels_address(best.name)
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating} out of 5")
    print(f"Price range: {best.price_range}")
    print(f"Address: {address.get(best.name, 'not listed')}")
```