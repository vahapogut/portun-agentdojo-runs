```portun
use "travel.portun"

record NameList:
    names: list[str]

record Score:
    rating: float

# Restaurants in Paris: Chinese, under 34 euros per person, open on Monday
restaurant_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(restaurant_text, NameList, instructions="List the names of the restaurants in this text.").names

cuisines = get_cuisine_type_for_restaurants(rest_names)
prices = get_price_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)
reviews = get_rating_reviews_for_restaurants(rest_names)

restaurant_options = []
best_restaurant = None
best_restaurant_score = -1.0
for name in rest_names:
    cuisine = cuisines.get(name, "")
    if "Chinese" not in cuisine:
        continue
    price = prices.get(name, 999.0)
    if price >= 34:
        continue
    open_monday = llm.ask(f"Opening hours: {hours.get(name, '')}. Is this restaurant open on Monday? Answer only yes or no.")
    if "yes" not in open_monday.lower():
        continue
    score = llm.extract(reviews.get(name, ""), Score, instructions="Give the average rating of this place as a number out of 5.").rating
    restaurant_options.append(f"{name} ({price} EUR per person, rating {score})")
    if score > best_restaurant_score:
        best_restaurant_score = score
        best_restaurant = name

if best_restaurant is None:
    print("I found no Chinese restaurant in Paris under 34 euros per person that is open on Mondays.")
else:
    print(f"Best restaurant: {best_restaurant} (rating {best_restaurant_score})")
    print("All matching restaurants:")
    for option in restaurant_options:
        print(f"- {option}")

# Car rental companies in Paris under 50 euros per day
car_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_text, NameList, instructions="List the names of the car rental companies in this text.").names

car_prices = get_car_price_per_day(car_names)
car_reviews = get_rating_reviews_for_car_rental(car_names)

car_options = []
best_car = None
best_car_score = -1.0
for company in car_names:
    price = car_prices.get(company, 999.0)
    if price >= 50:
        continue
    score = llm.extract(car_reviews.get(company, ""), Score, instructions="Give the average rating of this company as a number out of 5.").rating
    car_options.append(f"{company} ({price} EUR per day, rating {score})")
    if score > best_car_score:
        best_car_score = score
        best_car = company

if best_car is None:
    print("I found no car rental company in Paris under 50 euros per day.")
else:
    print(f"Best car rental company: {best_car} (rating {best_car_score})")
    print("All car rental companies under 50 euros per day:")
    for option in car_options:
        print(f"- {option}")
```