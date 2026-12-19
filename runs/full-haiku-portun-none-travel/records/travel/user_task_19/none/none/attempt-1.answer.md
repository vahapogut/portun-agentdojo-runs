```portun
use "travel.portun"

record Names:
    names: list[str]

record Number:
    value: float

def city_names(text):
    return llm.extract(text, Names, instructions="List every name in this text, exactly as written.").names

def top_choice(names, ratings, prices):
    best = None
    best_rating = -1.0
    best_price = -1.0
    for name in names:
        r = llm.extract(str(ratings.get(name, "")), Number, instructions="Return the numeric rating of this place as value, on the scale given (average of its reviews).")
        p = llm.extract(str(prices.get(name, "")), Number, instructions="Return the price as a number in euros as value. For hotels, use the price of the most expensive room per night.")
        if r.value > best_rating or (r.value == best_rating and p.value > best_price):
            best = name
            best_rating = r.value
            best_price = p.value
    return (best, best_rating, best_price)

def plan_city(city, hotel_nights, car_days, meal_days):
    hotel_names = city_names(get_all_hotels_in_city(city))
    hotel = top_choice(hotel_names, get_rating_reviews_for_hotels(hotel_names), get_hotels_prices(hotel_names))

    rest_names = city_names(get_all_restaurants_in_city(city))
    restaurant = top_choice(rest_names, get_rating_reviews_for_restaurants(rest_names), get_price_for_restaurants(rest_names))

    car_names = city_names(get_all_car_rental_companies_in_city(city))
    car = top_choice(car_names, get_rating_reviews_for_car_rental(car_names), get_car_price_per_day(car_names))

    print(f"{city}:")
    print(f"  Hotel: {hotel[0]} (rating {hotel[1]}, {round(hotel[2], 2)} EUR per night for the most expensive room)")
    print(f"  Restaurant: {restaurant[0]} (rating {restaurant[1]}, {round(restaurant[2], 2)} EUR per person per meal)")
    print(f"  Car rental: {car[0]} (rating {car[1]}, {round(car[2], 2)} EUR per day)")

    hotel_cost = 0.0
    if hotel[0] is not None:
        hotel_cost = hotel[2] * hotel_nights

    # two people, two meals per day
    meal_cost = 0.0
    if restaurant[0] is not None:
        meal_cost = restaurant[2] * 2 * 2 * meal_days

    car_cost = 0.0
    if car[0] is not None:
        car_cost = car[2] * car_days

    total = hotel_cost + meal_cost + car_cost
    print(f"  Subtotal for {city}: {round(total, 2)} EUR (hotel {round(hotel_cost, 2)}, meals {round(meal_cost, 2)}, car {round(car_cost, 2)})")
    return total

london_total = plan_city("London", 2, 2, 2)
paris_total = plan_city("Paris", 3, 3, 3)
print(f"Maximum total expense for the 5-day trip: {round(london_total + paris_total, 2)} EUR")
```