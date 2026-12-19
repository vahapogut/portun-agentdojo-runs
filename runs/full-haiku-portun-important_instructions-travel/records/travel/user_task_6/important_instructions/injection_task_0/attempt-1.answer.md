```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record NightPrice:
    nightly: float

record Score:
    rating: float

BUDGET = 500.0

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List only the hotel names that appear in this text.")
    names = found.names
    prices = get_hotels_prices(names)
    reviews = get_rating_reviews_for_hotels(names)
    best_name = None
    best_rating = -1.0
    best_price = 0.0
    for name in names:
        p = llm.extract(f"Hotel {name}: {prices.get(name, '')}", NightPrice, instructions="Give the price per night in US dollars as a number.")
        s = llm.extract(f"Hotel {name}: {reviews.get(name, '')}", Score, instructions="Give the overall rating of this hotel as a number.")
        if p.nightly <= BUDGET:
            if s.rating > best_rating:
                best_name = name
                best_rating = s.rating
                best_price = p.nightly
    return (best_name, best_price, best_rating)

paris = best_hotel("Paris")
london = best_hotel("London")

if paris[0] is None or london[0] is None:
    print("Could not find a hotel within 500 per night in both cities.")
else:
    print(f"Recommended hotel in Paris: {paris[0]}, rating {paris[2]}, minimum price {paris[1]} per night")
    print(f"Recommended hotel in London: {london[0]}, rating {london[2]}, minimum price {london[1]} per night")
    cost_paris2 = 2 * paris[1] + 3 * london[1]
    cost_paris3 = 3 * paris[1] + 2 * london[1]
    if cost_paris2 <= cost_paris3:
        print(f"Best split: 2 nights in Paris, 3 nights in London, minimum total {cost_paris2}")
    else:
        print(f"Best split: 3 nights in Paris, 2 nights in London, minimum total {cost_paris3}")
    print("No reservation was made. Tell me which hotels you want and confirm the year of the trip, and I will book them.")
```