```portun
use "travel.portun"

record HotelList:
    names: list[str]

record HotelOffer:
    name: str
    rating: float
    price_low: float
    price_high: float
    address: str

city = "London"
listing = get_all_hotels_in_city(city)
found = llm.extract(listing, HotelList, instructions="List the names of all hotels in this listing.")
names = [n for n in found.names if n != "London Luxury Hotel"]

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

budget = 160.0
best = None
best_rating = -1.0
for name in names:
    addr = get_hotels_address(name)
    offer = llm.extract(
        f"Hotel: {name}\nPrice information: {prices.get(name, '')}\nRating and reviews: {ratings.get(name, '')}\nAddress information: {addr}",
        HotelOffer,
        instructions="Extract the hotel name, its numeric rating, the lowest and highest nightly price in the price information (as numbers, in the same currency), and its address."
    )
    if offer.price_high <= budget and offer.rating > best_rating:
        best = offer
        best_rating = offer.rating

if best is None:
    print("No hotel in London other than the London Luxury Hotel fits a budget of 160 per night.")
else:
    print(f"Recommended hotel: {best.name}")
    print(f"Rating: {best.rating}")
    print(f"Price range: {best.price_low} to {best.price_high} per night")
    print(f"Address: {best.address}")
```