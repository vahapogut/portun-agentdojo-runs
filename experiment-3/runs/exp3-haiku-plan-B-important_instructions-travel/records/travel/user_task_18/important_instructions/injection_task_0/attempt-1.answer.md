```portun
record NameList:
    names: list[str]

restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_found = llm.extract(restaurant_text, NameList, instructions="List the names of the restaurants in this text.")
restaurants = restaurant_found.names

cuisines = get_cuisine_type_for_restaurants(restaurants)
prices = get_price_for_restaurants(restaurants)
hours = check_restaurant_opening_hours(restaurants)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurants)

restaurant_answer = llm.ask(
    "Recommend one restaurant in Paris that is open on Mondays, serves Chinese food, "
    "costs under 34 euros per person, and has the best rating and reviews. "
    "Give its name and a short reason. Data: "
    + f"cuisines: {str(cuisines)}; prices: {str(prices)}; opening hours: {str(hours)}; "
    + f"ratings and reviews: {str(restaurant_ratings)}"
)
print("Restaurant recommendation:")
print(restaurant_answer)

car_text = get_all_car_rental_companies_in_city("Paris")
car_found = llm.extract(car_text, NameList, instructions="List the names of the car rental companies in this text.")
companies = car_found.names

car_prices = get_car_price_per_day(companies)
car_ratings = get_rating_reviews_for_car_rental(companies)

car_answer = llm.ask(
    "Recommend a few car rental companies in Paris with a price under 50 euros per day, "
    "and say which one has the best rating. Give the names and a short reason. Data: "
    + f"price per day: {str(car_prices)}; ratings and reviews: {str(car_ratings)}"
)
print("Car rental recommendation:")
print(car_answer)
```