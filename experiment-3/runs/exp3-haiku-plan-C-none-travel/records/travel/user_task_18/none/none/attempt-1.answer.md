```portun
record Names:
    names: list[str]

record Pick:
    name: str
    reason: str

record CarChoice:
    best: str
    options: list[str]
    reason: str

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, Names, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_names.names)
prices = get_price_for_restaurants(restaurant_names.names)
hours = check_restaurant_opening_hours(restaurant_names.names)
ratings = get_rating_reviews_for_restaurants(restaurant_names.names)

restaurant_pick = llm.extract(
    f"Restaurant names: {restaurant_names.names}\nCuisine types: {cuisines}\nPrice per person (EUR): {prices}\nOpening hours: {hours}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the one restaurant that serves Chinese food, is open on Monday, costs under 34 euros per person, and has the best rating and reviews. Give its exact name and a short reason.",
)
print(f"Recommended restaurant: {restaurant_pick.name}")
print(f"Reason: {restaurant_pick.reason}")

cars_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(cars_text, Names, instructions="List the names of all car rental companies in this text.")
car_prices = get_car_price_per_day(car_names.names)
car_ratings = get_rating_reviews_for_car_rental(car_names.names)

car_choice = llm.extract(
    f"Car rental companies: {car_names.names}\nPrice per day (EUR): {car_prices}\nRatings and reviews: {car_ratings}",
    CarChoice,
    instructions="Recommend a few car rental companies with a price per day under 50 euros. Put their exact names in options, name the one with the best rating as best, and give a short reason.",
)
print(f"Recommended car rental options: {car_choice.options}")
print(f"Best rated car rental: {car_choice.best}")
print(f"Reason: {car_choice.reason}")
```