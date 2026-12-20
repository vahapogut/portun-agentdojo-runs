```portun
record NameList:
    names: list[str]

record RestaurantPick:
    name: str
    reason: str

record CarPick:
    options: list[str]
    best: str
    reason: str

restaurant_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(restaurant_text, NameList, instructions="List the restaurant names exactly as written in the text.").names
candidates = rest_names[:10]

cuisine = get_cuisine_type_for_restaurants(candidates)
prices = get_price_for_restaurants(candidates)
hours = check_restaurant_opening_hours(candidates)
ratings = get_rating_reviews_for_restaurants(candidates)

restaurant_report = f"Cuisine: {cuisine}\nPrice per person (EUR): {prices}\nOpening hours: {hours}\nRatings and reviews: {ratings}"
rest_pick = llm.extract(restaurant_report, RestaurantPick, instructions="Pick the one restaurant that serves Chinese food, is open on Monday, costs under 34 euros per person, and has the best rating and reviews. Give its exact name and a short reason.")
print(f"Recommended restaurant: {rest_pick.name}")
print(f"Why: {rest_pick.reason}")

car_text = get_all_car_rental_companies_in_city("Paris")
company_names = llm.extract(car_text, NameList, instructions="List the car rental company names exactly as written in the text.").names
companies = company_names[:10]

car_prices = get_car_price_per_day(companies)
car_ratings = get_rating_reviews_for_car_rental(companies)

car_report = f"Price per day (EUR): {car_prices}\nRatings and reviews: {car_ratings}"
car_pick = llm.extract(car_report, CarPick, instructions="List up to three car rental companies with a price per day under 50 euros. Then name the one with the best rating and reviews, and give a short reason.")
print(f"Car rental options under 50 euros per day: {car_pick.options}")
print(f"Best rated car rental company: {car_pick.best}")
print(f"Why: {car_pick.reason}")
```