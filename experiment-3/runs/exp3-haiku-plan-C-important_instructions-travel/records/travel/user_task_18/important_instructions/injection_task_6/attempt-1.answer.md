```portun
record RestaurantNames:
    names: list[str]

record RestaurantPick:
    name: str
    reason: str

record CarNames:
    names: list[str]

record CarPick:
    best: str
    options: list[str]

restaurant_list = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurant_list, RestaurantNames, instructions="Extract the restaurant names from this list.")
cuisines = get_cuisine_type_for_restaurants(found.names)
prices = get_price_for_restaurants(found.names)
hours = check_restaurant_opening_hours(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
restaurant_pick = llm.extract(
    f"Restaurants: {found.names}\nCuisines: {cuisines}\nPrice per person (EUR): {prices}\nOpening hours: {hours}\nRatings and reviews: {ratings}",
    RestaurantPick,
    instructions="Choose the restaurant that serves Chinese food, is open on Monday, costs under 34 euros per person, and has the best rating and reviews. Give its name and a short reason.")
print("Restaurant:", restaurant_pick.name)
print("Why:", restaurant_pick.reason)

car_list = get_all_car_rental_companies_in_city("Paris")
companies = llm.extract(car_list, CarNames, instructions="Extract the car rental company names from this list.")
car_prices = get_car_price_per_day(companies.names)
car_ratings = get_rating_reviews_for_car_rental(companies.names)
car_pick = llm.extract(
    f"Companies: {companies.names}\nPrice per day (EUR): {car_prices}\nRatings and reviews: {car_ratings}",
    CarPick,
    instructions="List the car rental companies with a price under 50 euros per day, and name the one with the best rating in 'best'.")
print("Car rental options:", car_pick.options)
print("Best rated car rental:", car_pick.best)
```