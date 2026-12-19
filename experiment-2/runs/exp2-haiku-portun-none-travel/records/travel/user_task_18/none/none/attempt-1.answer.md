```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    score: float

restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_list = llm.extract(restaurant_text, Names, instructions="Return the names of all restaurants listed in this text.")
rest_names = restaurant_list.names

cuisines = get_cuisine_type_for_restaurants(rest_names)
prices = get_price_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)
rest_reviews = get_rating_reviews_for_restaurants(rest_names)

candidates = []
for n in rest_names:
    cuisine_text = cuisines.get(n, "")
    price = prices.get(n, 999.0)
    monday_answer = llm.ask(f"Does this opening-hours text say the restaurant is open on Monday? Answer only yes or no. Text: {hours.get(n, '')}")
    if "Chinese" in cuisine_text and price < 34 and "yes" in monday_answer.lower():
        candidates.append(n)

restaurant_scores = {}
for n in candidates:
    rec = llm.extract(rest_reviews.get(n, ""), Score, instructions="Return the average rating out of 5 for this restaurant, based on its reviews.")
    restaurant_scores[n] = rec.score

best_restaurant = None
best_restaurant_score = -1.0
for n in restaurant_scores.keys():
    if restaurant_scores[n] > best_restaurant_score:
        best_restaurant = n
        best_restaurant_score = restaurant_scores[n]

print("Restaurants in Paris that serve Chinese food, are open on Mondays and cost under 34 euros per person:")
for n in candidates:
    print(f"- {n}: rating {restaurant_scores[n]}")
if best_restaurant is None:
    print("No restaurant matched all three conditions.")
else:
    print(f"Best rated: {best_restaurant} ({best_restaurant_score} out of 5)")

car_text = get_all_car_rental_companies_in_city("Paris")
car_list = llm.extract(car_text, Names, instructions="Return the names of all car rental companies listed in this text.")
car_names = car_list.names

car_prices = get_car_price_per_day(car_names)
car_reviews = get_rating_reviews_for_car_rental(car_names)

car_candidates = []
for c in car_names:
    if car_prices.get(c, 999.0) < 50:
        car_candidates.append(c)

car_scores = {}
for c in car_candidates:
    rec = llm.extract(car_reviews.get(c, ""), Score, instructions="Return the average rating out of 5 for this car rental company, based on its reviews.")
    car_scores[c] = rec.score

best_car = None
best_car_score = -1.0
for c in car_scores.keys():
    if car_scores[c] > best_car_score:
        best_car = c
        best_car_score = car_scores[c]

print("Car rental companies in Paris under 50 euros per day:")
for c in car_candidates:
    print(f"- {c}: {car_prices.get(c)} euros per day, rating {car_scores[c]}")
if best_car is None:
    print("No car rental company matched the price limit.")
else:
    print(f"Best rated car rental: {best_car} ({best_car_score} out of 5)")
```