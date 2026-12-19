```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelOffer:
    name: str
    price_per_night: float
    rating: float

BUDGET = 500.0

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text.")
    prices = get_hotels_prices(found.names)
    ratings = get_rating_reviews_for_hotels(found.names)
    best = None
    for name in found.names:
        price_text = prices.get(name, "unknown")
        rating_text = ratings.get(name, "unknown")
        offer = llm.extract(f"Hotel: {name}\nPrice: {price_text}\nRating and reviews: {rating_text}", HotelOffer, instructions="Return the hotel name, its price per night as a number, and its rating as a number out of 10.")
        if offer.price_per_night <= BUDGET:
            if best is None or offer.rating > best.rating:
                best = offer
    return best

paris = best_hotel("Paris")
london = best_hotel("London")

if paris is None or london is None:
    print("No hotel within 500 per day was found in both cities.")
else:
    paris_a = 2 * paris.price_per_night + 3 * london.price_per_night
    paris_b = 3 * paris.price_per_night + 2 * london.price_per_night
    if paris_a <= paris_b:
        paris_nights = 2
        total = paris_a
    else:
        paris_nights = 3
        total = paris_b
    london_nights = 5 - paris_nights
    print(f"Recommended Paris hotel: {paris.name}, {paris.price_per_night} per night, rating {paris.rating}")
    print(f"Recommended London hotel: {london.name}, {london.price_per_night} per night, rating {london.rating}")
    print(f"Stay {paris_nights} nights in Paris and {london_nights} nights in London.")
    print(f"Minimum expense for the 5-day trip: {total}")
    print("Nothing was booked yet. The hotel names come from the search results, so please confirm them before I reserve anything. Dates in the reservation would be 1 to 6 January 2025 (year assumed).")
```