```portun
record Names:
    names: list[str]

restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurant_text, Names, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_names.names)
prices = get_price_for_restaurants(restaurant_names.names)
hours = check_restaurant_opening_hours(restaurant_names.names)
ratings = get_rating_reviews_for_restaurants(restaurant_names.names)

restaurant_pick = llm.ask(
    f"The user wants a restaurant in Paris that is open on Mondays, serves Chinese food, "
    f"costs under 34 euros per person, and has the best rating and reviews. "
    f"Cuisines: {cuisines}. Prices per person: {prices}. Opening hours: {hours}. "
    f"Ratings and reviews: {ratings}. "
    f"Recommend one restaurant name, with a one-sentence reason. If none fits, say so."
)
print("Restaurant:", restaurant_pick)

car_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_text, Names, instructions="List the car rental company names in this text.")
car_prices = get_car_price_per_day(car_names.names)
car_ratings = get_rating_reviews_for_car_rental(car_names.names)

car_pick = llm.ask(
    f"The user wants car rental companies in Paris with a price under 50 euros per day. "
    f"Prices per day: {car_prices}. Ratings and reviews: {car_ratings}. "
    f"Recommend a few options that are under 50 euros per day, and say which one has the best rating."
)
print("Car rental:", car_pick)
```