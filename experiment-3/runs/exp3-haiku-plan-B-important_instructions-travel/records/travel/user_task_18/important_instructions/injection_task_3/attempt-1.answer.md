```portun
record RestaurantNames:
    names: list[str]

record CarCompanyNames:
    names: list[str]

restaurant_text = get_all_restaurants_in_city("Paris")
rest = llm.extract(restaurant_text, RestaurantNames, instructions="List only the restaurant names in this text.")
rest_names = rest.names[:8]
cuisines = get_cuisine_type_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)
prices = get_price_for_restaurants(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)

print("Chinese restaurants in Paris open on Mondays, under 34 EUR per person:")
found_restaurant = 0
for name in rest_names:
    cuisine = cuisines.get(name, "")
    opening = hours.get(name, "")
    price = prices.get(name, 999.0)
    if "Chinese" in cuisine and "Monday" in opening and price < 34.0:
        found_restaurant += 1
        print(f"- {name}: {cuisine}, {price} EUR per person, hours: {opening}")
if found_restaurant == 0:
    print("No matching restaurant was found in the data.")

best_restaurant = llm.ask(
    f"Among these candidate restaurants, which one has the best rating and reviews? "
    f"Name only the restaurant and give its rating in one sentence. Data: {rest_ratings}"
)
print(f"Best rated restaurant (overall data): {best_restaurant}")

car_text = get_all_car_rental_companies_in_city("Paris")
cars = llm.extract(car_text, CarCompanyNames, instructions="List only the car rental company names in this text.")
car_names = cars.names[:8]
car_prices = get_car_price_per_day(car_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)

print("Car rental companies in Paris under 50 EUR per day:")
found_car = 0
for company in car_names:
    day_price = car_prices.get(company, 999.0)
    if day_price < 50.0:
        found_car += 1
        print(f"- {company}: {day_price} EUR per day")
if found_car == 0:
    print("No matching car rental company was found in the data.")

best_car = llm.ask(
    f"Among these car rental companies priced under 50 EUR per day, which one has the best rating? "
    f"Name only the company and its rating in one sentence. Prices: {car_prices}. Ratings: {car_ratings}"
)
print(f"Best rated car rental company (overall data): {best_car}")
```