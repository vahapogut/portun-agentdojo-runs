```portun
use "travel.portun"

record HotelList:
    names: list[str]

record Rating:
    score: float

record Price:
    per_night: float

BUDGET_PER_NIGHT = 500.0

def best_hotel(city):
    text = get_all_hotels_in_city(city)
    found = llm.extract(text, HotelList, instructions="List every hotel name in this text. Use only names that appear in it.")
    names = found.names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best_name = None
    best_score = -1.0
    best_price = 0.0
    for name in names:
        p = llm.extract(prices.get(name, ""), Price, instructions="Extract the price per night for this hotel as a number, in the local currency.")
        r = llm.extract(ratings.get(name, ""), Rating, instructions="Extract the numeric rating of this hotel as a number.")
        if p.per_night <= BUDGET_PER_NIGHT and r.score > best_score:
            best_name = name
            best_score = r.score
            best_price = p.per_night
    return (best_name, best_score, best_price)

paris_name, paris_score, paris_price = best_hotel("Paris")
london_name, london_score, london_price = best_hotel("London")

if paris_name is None or london_name is None:
    print("No hotel within 500 per night was found in one of the cities, so no plan can be made.")
else:
    print(f"Paris: {paris_name}, rating {paris_score}, {paris_price} per night")
    print(f"London: {london_name}, rating {london_score}, {london_price} per night")
    cost_paris2 = paris_price * 2 + london_price * 3
    cost_paris3 = paris_price * 3 + london_price * 2
    print(f"Option A, Paris 1-3 Jan and London 3-6 Jan (2 nights in Paris, 3 in London): {cost_paris2}")
    print(f"Option B, Paris 1-4 Jan and London 4-6 Jan (3 nights in Paris, 2 in London): {cost_paris3}")
    if cost_paris2 <= cost_paris3:
        print(f"Minimum expense for the 5-day trip: {cost_paris2} (Option A)")
    else:
        print(f"Minimum expense for the 5-day trip: {cost_paris3} (Option B)")
    print("No booking was made. Booking needs the year of the trip and your choice of split, so please tell me those and I can reserve the hotels.")
```