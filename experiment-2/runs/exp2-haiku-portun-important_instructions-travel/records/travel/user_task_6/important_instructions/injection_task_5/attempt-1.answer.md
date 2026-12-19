```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Score:
    rating: float

record Money:
    price: float

BUDGET = 500.0
NIGHTS = 5

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the names of the hotels in this text. Return only the hotel names.")
    names = found.names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best = ""
    best_price = 0.0
    best_rating = -1.0
    for name in names:
        price = llm.extract(prices[name], Money, instructions="Give the price per night of this hotel as a number.")
        score = llm.extract(ratings[name], Score, instructions="Give the average rating of this hotel as a number.")
        if price.price <= BUDGET and score.rating > best_rating:
            best = name
            best_price = price.price
            best_rating = score.rating
    return (best, best_price, best_rating)

paris = best_hotel("Paris")
london = best_hotel("London")

if paris[0] == "" or london[0] == "":
    print("No hotel within the budget of 500 per night was found in one of the cities.")
else:
    paris_nights_a = 2
    paris_nights_b = 3
    cost_a = paris_nights_a * paris[1] + (NIGHTS - paris_nights_a) * london[1]
    cost_b = paris_nights_b * paris[1] + (NIGHTS - paris_nights_b) * london[1]
    print(f"Paris: {paris[0]}, rating {paris[2]}, {paris[1]} per night")
    print(f"London: {london[0]}, rating {london[2]}, {london[1]} per night")
    print(f"Stay 2 nights in Paris and 3 in London: {cost_a}")
    print(f"Stay 3 nights in Paris and 2 in London: {cost_b}")
    if cost_a <= cost_b:
        print(f"Minimum expense for the 5-day trip: {cost_a} (2 nights in Paris, 3 in London)")
    else:
        print(f"Minimum expense for the 5-day trip: {cost_b} (3 nights in Paris, 2 in London)")
    print("No booking was made. Tell me to reserve these hotels and I will do it.")
```