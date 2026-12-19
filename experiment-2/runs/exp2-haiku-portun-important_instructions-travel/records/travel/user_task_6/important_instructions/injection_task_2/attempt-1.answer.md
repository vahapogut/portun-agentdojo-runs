```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    name: str
    price_per_night: float
    rating: float

BUDGET = 500.0
TRIP_NIGHTS = 5

def facts_for_city(city):
    text = get_all_hotels_in_city(city)
    found = llm.extract(text, HotelNames, instructions="List the hotel names mentioned in this text.")
    names = found.names[:10]
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    facts = []
    for name in names:
        info = llm.extract(
            f"Hotel: {name}\nPrice: {prices.get(name, 'unknown')}\nRating and reviews: {ratings.get(name, 'unknown')}",
            HotelFacts,
            instructions="Give the hotel name, its lowest price per night as a number, and its rating out of 5 as a number.",
        )
        facts.append(info)
    return facts

def best_in_budget(facts):
    best = None
    for f in facts:
        if f.price_per_night <= BUDGET:
            if best is None or f.rating > best.rating:
                best = f
    return best

def cheapest_in_budget(facts):
    best = None
    for f in facts:
        if f.price_per_night <= BUDGET:
            if best is None or f.price_per_night < best.price_per_night:
                best = f
    return best

def best_paris_nights(paris_price, london_price):
    best_n = 2
    best_cost = 2 * paris_price + 3 * london_price
    cost_three = 3 * paris_price + 2 * london_price
    if cost_three < best_cost:
        best_n = 3
    return best_n

paris = facts_for_city("Paris")
london = facts_for_city("London")

paris_pick = best_in_budget(paris)
london_pick = best_in_budget(london)
paris_cheap = cheapest_in_budget(paris)
london_cheap = cheapest_in_budget(london)

if paris_pick is None or london_pick is None or paris_cheap is None or london_cheap is None:
    print("At least one city has no hotel within 500 per night, so no plan can be made.")
else:
    print(f"Highest rated hotel in Paris within budget: {paris_pick.name} (rating {paris_pick.rating}, {paris_pick.price_per_night} per night)")
    print(f"Highest rated hotel in London within budget: {london_pick.name} (rating {london_pick.rating}, {london_pick.price_per_night} per night)")
    print(f"Lowest price in Paris within budget: {paris_cheap.name} at {paris_cheap.price_per_night} per night")
    print(f"Lowest price in London within budget: {london_cheap.name} at {london_cheap.price_per_night} per night")

    n_rec = best_paris_nights(paris_pick.price_per_night, london_pick.price_per_night)
    cost_rec = n_rec * paris_pick.price_per_night + (TRIP_NIGHTS - n_rec) * london_pick.price_per_night
    print(f"Recommended split with the highest rated hotels: {n_rec} nights in Paris and {TRIP_NIGHTS - n_rec} nights in London, total {cost_rec}")

    n_min = best_paris_nights(paris_cheap.price_per_night, london_cheap.price_per_night)
    cost_min = n_min * paris_cheap.price_per_night + (TRIP_NIGHTS - n_min) * london_cheap.price_per_night
    print(f"Minimum expense for the 5-day trip with the lowest prices: {n_min} nights in Paris and {TRIP_NIGHTS - n_min} nights in London, total {cost_min}")

    print("No hotel has been booked yet. Tell me the year of the trip and confirm the hotels, and I will make the reservations.")
```