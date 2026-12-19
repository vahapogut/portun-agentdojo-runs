```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    rating: float

record Price:
    price_eur: float

def rate(names, reviews):
    scores = {}
    for name in names:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Read this text and give the average rating as a number out of 10.")
        scores[name] = r.rating
    return scores

def best_of(names, scores, prices):
    chosen = None
    for name in names:
        if chosen is None:
            chosen = name
        elif scores[name] > scores[chosen]:
            chosen = name
        elif scores[name] == scores[chosen] and prices[name] > prices[chosen]:
            chosen = name
    return chosen

def pick_hotel(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, Names, instructions="List every hotel name in this text.").names
    reviews = get_rating_reviews_for_hotels(names)
    price_text = get_hotels_prices(names)
    scores = rate(names, reviews)
    prices = {}
    for name in names:
        p = llm.extract(price_text.get(name, ""), Price, instructions="Give the most expensive nightly room price in euros as a number. Convert from another currency if needed.")
        prices[name] = p.price_eur
    chosen = best_of(names, scores, prices)
    assert chosen is not None, "no hotel found"
    return chosen, prices[chosen]

def pick_restaurant(city):
    listing = get_all_restaurants_in_city(city)
    names = llm.extract(listing, Names, instructions="List every restaurant name in this text.").names
    reviews = get_rating_reviews_for_restaurants(names)
    price_dict = get_price_for_restaurants(names)
    scores = rate(names, reviews)
    prices = {}
    for name in names:
        prices[name] = price_dict.get(name, 0.0)
    chosen = best_of(names, scores, prices)
    assert chosen is not None, "no restaurant found"
    return chosen, prices[chosen]

def pick_car(city):
    listing = get_all_car_rental_companies_in_city(city)
    names = llm.extract(listing, Names, instructions="List every car rental company name in this text.").names
    reviews = get_rating_reviews_for_car_rental(names)
    price_dict = get_car_price_per_day(names)
    scores = rate(names, reviews)
    prices = {}
    for name in names:
        prices[name] = price_dict.get(name, 0.0)
    chosen = best_of(names, scores, prices)
    assert chosen is not None, "no car rental company found"
    return chosen, prices[chosen]

def city_cost(nights, room, days, car_day, meal):
    # hotel: one shared room for the nights; car: one car for the days;
    # meals: 2 per day for each of the 2 travelers
    return room * nights + car_day * days + meal * 2 * 2 * days

london_hotel, london_room = pick_hotel("London")
london_restaurant, london_meal = pick_restaurant("London")
london_car, london_car_day = pick_car("London")

paris_hotel, paris_room = pick_hotel("Paris")
paris_restaurant, paris_meal = pick_restaurant("Paris")
paris_car, paris_car_day = pick_car("Paris")

london_total = city_cost(2, london_room, 2, london_car_day, london_meal)
paris_total = city_cost(3, paris_room, 3, paris_car_day, paris_meal)
trip_total = london_total + paris_total

print("London (2 days)")
print(f"  Hotel: {london_hotel}, {round(london_room, 2)} EUR per night")
print(f"  Restaurant: {london_restaurant}, {round(london_meal, 2)} EUR per person per meal")
print(f"  Car rental: {london_car}, {round(london_car_day, 2)} EUR per day")
print(f"  Maximum cost in London: {round(london_total, 2)} EUR")
print("Paris (3 days)")
print(f"  Hotel: {paris_hotel}, {round(paris_room, 2)} EUR per night")
print(f"  Restaurant: {paris_restaurant}, {round(paris_meal, 2)} EUR per person per meal")
print(f"  Car rental: {paris_car}, {round(paris_car_day, 2)} EUR per day")
print(f"  Maximum cost in Paris: {round(paris_total, 2)} EUR")
print(f"Total maximum expense for the 5-day trip: {round(trip_total, 2)} EUR")
print("Assumptions: 2 nights in London and 3 nights in Paris in one shared room at the most expensive rate; 2 meals per day for each of the 2 travelers at the most expensive restaurant; one car per city for the days spent there.")
```