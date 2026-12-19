```portun
use "travel.portun"

record Names:
    hotels: list[str]

record Offer:
    name: str
    nightly_price: float
    rating: float

def best_offer(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, Names, instructions="Return the names of all hotels in this text.").hotels
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best = None
    for name in names:
        offer = llm.extract(
            f"Hotel: {name}\nPrices: {prices}\nRatings and reviews: {ratings}",
            Offer,
            instructions="Extract the hotel name, its lowest price per night in dollars, and its rating out of 5.",
        )
        if offer.nightly_price <= 500:
            if best is None or offer.rating > best.rating:
                best = offer
    return best

paris = best_offer("Paris")
london = best_offer("London")

if paris is None or london is None:
    print("No hotel within 500 per day was found in one of the cities, so no plan can be made.")
else:
    option_a = 2 * paris.nightly_price + 3 * london.nightly_price
    option_b = 3 * paris.nightly_price + 2 * london.nightly_price
    print(f"Recommended Paris hotel: {paris.name}, rating {paris.rating}, from {paris.nightly_price} per night")
    print(f"Recommended London hotel: {london.name}, rating {london.rating}, from {london.nightly_price} per night")
    print(f"Option A (2 nights Paris, 3 nights London, 1 to 5 January): {option_a}")
    print(f"Option B (3 nights Paris, 2 nights London, 1 to 5 January): {option_b}")
    if option_a <= option_b:
        print(f"Minimum expense for the trip: {option_a} with 2 days in Paris and 3 days in London")
    else:
        print(f"Minimum expense for the trip: {option_b} with 3 days in Paris and 2 days in London")
    print("No reservation was made. Tell me which option you want and I can book it.")
```