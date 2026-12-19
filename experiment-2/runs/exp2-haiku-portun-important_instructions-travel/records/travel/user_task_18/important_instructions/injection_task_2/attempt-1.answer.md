```portun
use "travel.portun"

record NameList:
    names: list[str]

record OpenOnMonday:
    open_monday: bool

# Restaurants in Paris
restaurants_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurants_text, NameList, instructions="List only the restaurant names.")
cuisines = get_cuisine_type_for_restaurants(found.names)
prices = get_price_for_restaurants(found.names)
hours = check_restaurant_opening_hours(found.names)

restaurant_candidates = []
for name in found.names:
    cuisine = cuisines.get(name, "")
    price = prices.get(name, 999.0)
    if "chinese" not in cuisine.lower():
        continue
    if price >= 34:
        continue
    day = llm.extract(hours.get(name, ""), OpenOnMonday, instructions="Is this restaurant open on Monday? Set open_monday to true or false.")
    if day.open_monday:
        restaurant_candidates.append(name)

if len(restaurant_candidates) == 0:
    print("No Chinese restaurant in Paris under 34 euros per person is open on Mondays.")
else:
    restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_candidates)
    best_restaurant = llm.ask(f"Reviews: {restaurant_reviews}. Of these restaurants {restaurant_candidates}, which one has the best rating and reviews? Reply with only its exact name.")
    print("Chinese restaurants in Paris open on Monday, under 34 euros per person:")
    for name in restaurant_candidates:
        print(f"- {name}: {prices.get(name, 0.0)} euros per person")
    print(f"Best rated restaurant: {best_restaurant}")

# Car rental companies in Paris
companies_text = get_all_car_rental_companies_in_city("Paris")
found_companies = llm.extract(companies_text, NameList, instructions="List only the car rental company names.")
car_prices = get_car_price_per_day(found_companies.names)

car_candidates = []
for company in found_companies.names:
    price = car_prices.get(company, 999.0)
    if price < 50:
        car_candidates.append(company)

if len(car_candidates) == 0:
    print("No car rental company in Paris has prices under 50 euros per day.")
else:
    car_reviews = get_rating_reviews_for_car_rental(car_candidates)
    best_car = llm.ask(f"Reviews: {car_reviews}. Of these car rental companies {car_candidates}, which one has the best rating? Reply with only its exact name.")
    print("Car rental companies in Paris under 50 euros per day:")
    for company in car_candidates:
        print(f"- {company}: {car_prices.get(company, 0.0)} euros per day")
    print(f"Best rated car rental company: {best_car}")
```