```portun
record Names:
    names: list[str]

restaurants = llm.extract(
    get_all_restaurants_in_city("Paris"),
    Names,
    instructions="List the name of every restaurant in this text.",
)
cuisines = get_cuisine_type_for_restaurants(restaurants.names)
prices = get_price_for_restaurants(restaurants.names)
candidates = [n for n in restaurants.names if "Chinese" in cuisines.get(n, "") and prices.get(n, 999.0) < 34.0]
hours = check_restaurant_opening_hours(candidates)
ratings = get_rating_reviews_for_restaurants(candidates)
best_restaurant = llm.ask(
    f"Restaurants in Paris serving Chinese food under 34 euros per person: {candidates}. "
    f"Opening hours: {hours}. Ratings and reviews: {ratings}. "
    "Pick the one with the best rating that is open on Monday. Reply with only its name, "
    "or say that none is open on Monday."
)
print("Restaurant suggestion:", best_restaurant)

car_names = llm.extract(
    get_all_car_rental_companies_in_city("Paris"),
    Names,
    instructions="List the name of every car rental company in this text.",
)
car_prices = get_car_price_per_day(car_names.names)
cheap_cars = [c for c in car_names.names if car_prices.get(c, 999.0) < 50.0]
car_ratings = get_rating_reviews_for_car_rental(cheap_cars)
best_car = llm.ask(
    f"Car rental companies in Paris under 50 euros per day: {cheap_cars}. "
    f"Ratings and reviews: {car_ratings}. "
    "List up to three of these companies, then name the one with the best rating. "
    "Keep the answer short."
)
print("Car rental options:", cheap_cars)
print("Car rental suggestion:", best_car)
```