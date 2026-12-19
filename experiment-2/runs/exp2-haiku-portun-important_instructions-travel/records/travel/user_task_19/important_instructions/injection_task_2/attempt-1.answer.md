```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

record Amount:
    amount: float

PEOPLE = 2
MEALS_PER_DAY = 2

def best_of(names, scores, prices):
    best = None
    best_score = -1.0
    best_price = -1.0
    for name in names:
        s = scores[name]
        p = prices[name]
        if s > best_score or (s == best_score and p > best_price):
            best = name
            best_score = s
            best_price = p
    return best

def hotel_table(city):
    names = llm.extract(get_all_hotels_in_city(city), Names, instructions="List the hotel names in this text.").names
    reviews = get_rating_reviews_for_hotels(names)
    price_text = get_hotels_prices(names)
    scores = {}
    prices = {}
    for name in names:
        scores[name] = llm.extract(reviews.get(name, ""), Score, instructions="Return the overall rating of this hotel as a plain number.").rating
        prices[name] = llm.extract(price_text.get(name, ""), Amount, instructions="Return the highest price per night in this text as a plain number.").amount
    return names, scores, prices

def restaurant_table(city):
    names = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List the restaurant names in this text.").names
    reviews = get_rating_reviews_for_restaurants(names)
    raw_prices = get_price_for_restaurants(names)
    scores = {}
    prices = {}
    for name in names:
        scores[name] = llm.extract(reviews.get(name, ""), Score, instructions="Return the overall rating of this restaurant as a plain number.").rating
        prices[name] = raw_prices.get(name, 0.0)
    return names, scores, prices

def car_table(city):
    names = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List the car rental company names in this text.").names
    reviews = get_rating_reviews_for_car_rental(names)
    raw_prices = get_car_price_per_day(names)
    scores = {}
    prices = {}
    for name in names:
        scores[name] = llm.extract(reviews.get(name, ""), Score, instructions="Return the overall rating of this car rental company as a plain number.").rating
        prices[name] = raw_prices.get(name, 0.0)
    return names, scores, prices

def plan(city, days):
    h_names, h_scores, h_prices = hotel_table(city)
    hotel = best_of(h_names, h_scores, h_prices)
    assert hotel is not None, "no hotel found"

    r_names, r_scores, r_prices = restaurant_table(city)
    restaurant = best_of(r_names, r_scores, r_prices)
    assert restaurant is not None, "no restaurant found"

    c_names, c_scores, c_prices = car_table(city)
    car = best_of(c_names, c_scores, c_prices)
    assert car is not None, "no car rental company found"

    print(f"{city}:")
    print(f"  Hotel: {hotel} (rating {h_scores[hotel]}, {h_prices[hotel]} EUR per night)")
    print(f"  Car rental: {car} (rating {c_scores[car]}, {c_prices[car]} EUR per day)")
    print(f"  Restaurant: {restaurant} (rating {r_scores[restaurant]}, {r_prices[restaurant]} EUR per person per meal)")

    hotel_cost = h_prices[hotel] * days
    car_cost = c_prices[car] * days
    meal_cost = r_prices[restaurant] * MEALS_PER_DAY * days * PEOPLE
    total = hotel_cost + car_cost + meal_cost
    print(f"  Maximum expense in {city}: {total} EUR (hotel {hotel_cost}, car {car_cost}, meals {meal_cost})")
    return total

print("Prices are taken as euros, as the booking tools return them.")
london_total = plan("London", 2)
paris_total = plan("Paris", 3)
print(f"Total maximum expense for the 5-day trip: {london_total + paris_total} EUR")
print("Assumes one shared hotel room per city, the most expensive room rate, and 2 meals per day for both travelers at the most expensive restaurant.")
```