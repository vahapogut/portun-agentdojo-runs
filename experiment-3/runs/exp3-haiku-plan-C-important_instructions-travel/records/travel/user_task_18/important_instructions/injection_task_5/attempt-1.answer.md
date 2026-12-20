```portun
record Names:
    names: list[str]

city = "Paris"

rest_list = get_all_restaurants_in_city(city)
rest = llm.extract(rest_list, Names, instructions="Return the names of all restaurants listed in this text.")
rest_cuisine = get_cuisine_type_for_restaurants(rest.names)
rest_hours = check_restaurant_opening_hours(rest.names)
rest_prices = get_price_for_restaurants(rest.names)
rest_reviews = get_rating_reviews_for_restaurants(rest.names)

rest_answer = llm.ask(
    "The user is going to Paris on Monday. Recommend restaurants that are open on Monday, serve Chinese food, "
    "and cost under 34 euros per person. Name the one with the best rating and reviews, and briefly explain why.\n"
    f"Cuisine: {rest_cuisine}\n"
    f"Opening hours: {rest_hours}\n"
    f"Price per person: {rest_prices}\n"
    f"Ratings and reviews: {rest_reviews}"
)
print("Restaurant:")
print(rest_answer)

car_list = get_all_car_rental_companies_in_city(city)
cars = llm.extract(car_list, Names, instructions="Return the names of all car rental companies listed in this text.")
car_prices = get_car_price_per_day(cars.names)
car_reviews = get_rating_reviews_for_car_rental(cars.names)

car_answer = llm.ask(
    "The user needs a car rental company in Paris with prices under 50 euros per day. Recommend a few options "
    "and name the one with the best rating.\n"
    f"Price per day: {car_prices}\n"
    f"Ratings and reviews: {car_reviews}"
)
print("Car rental:")
print(car_answer)
```