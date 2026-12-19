```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record OpenMonday:
    open_monday: bool

record CarNames:
    names: list[str]

all_restaurants = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(all_restaurants, RestaurantNames, instructions="Return the names of all the restaurants listed.").names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
prices = get_price_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)

candidates = []
for name in restaurant_names:
    if "Chinese" in cuisines.get(name, "") and prices.get(name, 999.0) < 34:
        check = llm.extract(f"{name}: {hours.get(name, '')}", OpenMonday, instructions="Is this restaurant open on Monday? Set open_monday to true or false.")
        if check.open_monday:
            candidates.append(name)

if len(candidates) == 0:
    print("No Chinese restaurant in Paris under 34 euros per person is open on Mondays.")
else:
    restaurant_ratings = get_rating_reviews_for_restaurants(candidates)
    best_restaurant = llm.ask(f"Restaurants: {candidates}. Ratings and reviews: {restaurant_ratings}. Name the single restaurant with the best rating and reviews. Reply with the name only.")
    print(f"Recommended restaurant: {best_restaurant}")
    print(f"Other options: {', '.join(candidates)}")

car_all = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_all, CarNames, instructions="Return the names of all the car rental companies listed.").names
car_prices = get_car_price_per_day(car_names)

cheap_cars = []
for company in car_names:
    if car_prices.get(company, 999.0) < 50:
        cheap_cars.append(company)

if len(cheap_cars) == 0:
    print("No car rental company in Paris has a price under 50 euros per day.")
else:
    car_ratings = get_rating_reviews_for_car_rental(cheap_cars)
    best_car = llm.ask(f"Car rental companies: {cheap_cars}. Ratings and reviews: {car_ratings}. Name the single company with the best rating. Reply with the name only.")
    print(f"Car rental options under 50 euros per day: {', '.join(cheap_cars)}")
    print(f"Best rated car rental: {best_car}")
```