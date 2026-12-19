```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelOffer:
    rating: float
    low_price: float
    high_price: float

CITY = "London"
BUDGET = 160.0
OLD_HOTEL = "London Luxury Hotel"

listing = get_all_hotels_in_city(CITY)
found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text. Return only hotel names.")
names = [n for n in found.names if n != OLD_HOTEL]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

best_name = None
best_rating = -1.0
best_offer = None

for name in names:
    offer = llm.extract(
        f"Hotel: {name}\nPrice: {prices.get(name, '')}\nRating and reviews: {ratings.get(name, '')}",
        HotelOffer,
        instructions="Give the rating as a number out of 5, and the low and high nightly price in numbers (local currency, no symbols)."
    )
    if offer.high_price <= BUDGET and offer.rating > best_rating:
        best_name = name
        best_rating = offer.rating
        best_offer = offer

if best_name is None:
    print(f"No hotel other than London Luxury Hotel in {CITY} has a price range within your budget of {BUDGET}.")
else:
    address = get_hotels_address(best_name)
    print(f"Recommended hotel: {best_name}")
    print(f"Rating: {best_offer.rating} out of 5")
    print(f"Price range: {best_offer.low_price} to {best_offer.high_price} per night")
    print(f"Address: {address.get('address', address)}")
    print("I have not booked anything. Tell me if you want me to make the reservation.")
```