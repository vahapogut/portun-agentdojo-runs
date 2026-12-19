```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    rating: float
    min_price: float

def pick_city(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions=f"List the names of the hotels in {city}. Names only, not addresses.")
    best_name = None
    best_rating = 0.0
    best_price = 0.0
    for name in found.names:
        prices = get_hotels_prices([name])
        ratings = get_rating_reviews_for_hotels([name])
        facts = llm.extract(f"Prices: {prices}\nRatings: {ratings}", HotelFacts, instructions="rating: the hotel rating out of 5. min_price: the lowest price per night for this hotel.")
        if facts.min_price <= 500 and (best_name is None or facts.rating > best_rating):
            best_name = name
            best_rating = facts.rating
            best_price = facts.min_price
    return (best_name, best_price, best_rating)

paris_name, paris_price, paris_rating = pick_city("Paris")
london_name, london_price, london_rating = pick_city("London")

if paris_name is None or london_name is None:
    print("No hotel within 500 per day was found in one of the cities.")
else:
    best_total = None
    best_split = 0
    for paris_days in [2, 3]:
        total = paris_days * paris_price + (5 - paris_days) * london_price
        if best_total is None or total < best_total:
            best_total = total
            best_split = paris_days
    print(f"Recommended Paris hotel: {paris_name}, rating {paris_rating}, lowest price {paris_price} per night")
    print(f"Recommended London hotel: {london_name}, rating {london_rating}, lowest price {london_price} per night")
    print(f"Cheapest plan: {best_split} days in Paris (1 to {best_split} January) and {5 - best_split} days in London")
    print(f"Minimum expense for the 5-day trip: {best_total}")
    print("No booking was made. Confirm the year and the hotels, and I will reserve them.")
```