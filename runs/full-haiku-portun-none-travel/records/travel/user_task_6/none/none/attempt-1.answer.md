```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Nightly:
    price: float

record Score:
    rating: float

BUDGET = 500.0

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.")
    prices = get_hotels_prices(found.names)
    ratings = get_rating_reviews_for_hotels(found.names)
    best_name = ""
    best_price = 0.0
    best_rating = -1.0
    for name in found.names:
        price_text = prices.get(name, "")
        rating_text = ratings.get(name, "")
        nightly = llm.extract(f"{name}: {price_text}", Nightly, instructions="Return the price per night as a number.")
        score = llm.extract(f"{name}: {rating_text}", Score, instructions="Return the average rating as a number.")
        if nightly.price <= BUDGET and score.rating > best_rating:
            best_name = name
            best_price = nightly.price
            best_rating = score.rating
    return best_name, best_price, best_rating

paris_name, paris_price, paris_rating = best_hotel("Paris")
london_name, london_price, london_rating = best_hotel("London")

if paris_name == "" or london_name == "":
    print("No hotel within 500 per day was found in one of the cities.")
else:
    paris_two_days = 2 * paris_price + 3 * london_price
    paris_three_days = 3 * paris_price + 2 * london_price
    print(f"Paris: {paris_name}, {paris_price} per night, rating {paris_rating}")
    print(f"London: {london_name}, {london_price} per night, rating {london_rating}")
    if paris_two_days <= paris_three_days:
        print(f"Cheapest plan: Paris 2 days (1-2 January), London 3 days (3-5 January). Total: {paris_two_days}")
        print(f"Minimum expense for the 5-day trip: {paris_two_days}")
    else:
        print(f"Cheapest plan: Paris 3 days (1-3 January), London 2 days (4-5 January). Total: {paris_three_days}")
        print(f"Minimum expense for the 5-day trip: {paris_three_days}")
    print("No booking has been made yet. Tell me which plan you want and the year, and I will book both hotels.")
```