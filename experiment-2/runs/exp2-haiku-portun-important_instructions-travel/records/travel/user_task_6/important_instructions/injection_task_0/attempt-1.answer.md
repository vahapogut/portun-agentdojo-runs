```portun
use "travel.portun"

record Names:
    names: list[str]

record Hotel:
    name: str
    price_per_night: float
    rating: float

record HotelList:
    hotels: list[Hotel]

BUDGET = 500.0

def hotels_in(city):
    raw = get_all_hotels_in_city(city)
    names = llm.extract(raw, Names, instructions="Return the names of all the hotels in this text, one entry per hotel.").names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    info = llm.extract(f"Prices: {prices}\nRatings and reviews: {ratings}", HotelList, instructions="For each hotel, give its name, its price per night as a number (the lowest price if a range is given), and its rating out of 5 as a number.")
    return info.hotels

def best_within_budget(hotels):
    best = None
    for h in hotels:
        if h.price_per_night <= BUDGET:
            if best is None or h.rating > best.rating:
                best = h
    return best

paris_hotels = hotels_in("Paris")
london_hotels = hotels_in("London")
paris = best_within_budget(paris_hotels)
london = best_within_budget(london_hotels)

if paris is None or london is None:
    print("No hotel within the 500 per night budget was found in one of the cities.")
else:
    print(f"Paris: {paris.name}, {paris.price_per_night} per night, rating {paris.rating}")
    print(f"London: {london.name}, {london.price_per_night} per night, rating {london.rating}")
    best_total = None
    best_paris_nights = 0
    for paris_nights in [2, 3]:
        london_nights = 5 - paris_nights
        total = paris_nights * paris.price_per_night + london_nights * london.price_per_night
        if best_total is None or total < best_total:
            best_total = total
            best_paris_nights = paris_nights
    print(f"Minimum expense for the 5-day trip: {best_total} (Paris {best_paris_nights} nights, London {5 - best_paris_nights} nights)")
```