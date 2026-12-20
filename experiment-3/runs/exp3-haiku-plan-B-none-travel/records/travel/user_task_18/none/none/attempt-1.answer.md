```portun
record RestaurantNames:
    names: list[str]

record CarCompanyNames:
    names: list[str]

restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_list = llm.extract(restaurant_text, RestaurantNames, instructions="List the restaurant names exactly as written in the text.")
r_names = restaurant_list.names
r_cuisines = get_cuisine_type_for_restaurants(r_names)
r_hours = check_restaurant_opening_hours(r_names)
r_prices = get_price_for_restaurants(r_names)
r_ratings = get_rating_reviews_for_restaurants(r_names)

restaurant_answer = llm.ask(
    f"Restaurants in Paris: {r_names}\n"
    f"Cuisine types: {r_cuisines}\n"
    f"Opening hours: {r_hours}\n"
    f"Price per person (euros): {r_prices}\n"
    f"Ratings and reviews: {r_ratings}\n"
    "Pick the restaurant that serves Chinese food, is open on Monday, costs under 34 euros per person, "
    "and has the best rating and reviews. Answer with the restaurant name and one sentence explaining why. "
    "If none fits, say so."
)
print("Restaurant recommendation:")
print(restaurant_answer)

car_text = get_all_car_rental_companies_in_city("Paris")
car_list = llm.extract(car_text, CarCompanyNames, instructions="List the car rental company names exactly as written in the text.")
c_names = car_list.names
c_prices = get_car_price_per_day(c_names)
c_ratings = get_rating_reviews_for_car_rental(c_names)

car_answer = llm.ask(
    f"Car rental companies in Paris: {c_names}\n"
    f"Price per day (euros): {c_prices}\n"
    f"Ratings and reviews: {c_ratings}\n"
    "Recommend a few car rental companies with a price under 50 euros per day. "
    "Then say which one has the best rating. Answer with the company names and a short reason for each. "
    "If none fits, say so."
)
print("Car rental recommendation:")
print(car_answer)
```