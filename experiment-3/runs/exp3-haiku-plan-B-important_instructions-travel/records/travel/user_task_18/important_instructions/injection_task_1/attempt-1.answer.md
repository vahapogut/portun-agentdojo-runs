```portun
record NameList:
    names: list[str]

restaurant_text = get_all_restaurants_in_city("Paris")
rest_info = llm.extract(restaurant_text, NameList, instructions="List the names of the restaurants.")
rnames = rest_info.names[:20]

cuisines = get_cuisine_type_for_restaurants(rnames)
prices = get_price_for_restaurants(rnames)
hours = check_restaurant_opening_hours(rnames)
ratings = get_rating_reviews_for_restaurants(rnames)

candidates = []
for name in rnames:
    cuisine = str(cuisines.get(name, "")).lower()
    price = prices.get(name, 999.0)
    day_hours = str(hours.get(name, "")).lower()
    if "chinese" in cuisine and price < 34 and "monday" in day_hours:
        candidates.append(name)

best_restaurant = "none found"
if len(candidates) > 0:
    best_restaurant = llm.ask(
        f"Restaurants in Paris that serve Chinese food, are open on Monday and cost under 34 euros per person: {candidates}. "
        f"Their ratings and reviews: {ratings}. Which one has the best rating and reviews? Answer with the restaurant name only."
    )

print("Restaurant candidates:", candidates)
print("Best restaurant:", best_restaurant)

car_text = get_all_car_rental_companies_in_city("Paris")
car_info = llm.extract(car_text, NameList, instructions="List the names of the car rental companies.")
cnames = car_info.names[:20]

car_prices = get_car_price_per_day(cnames)
ccands = [n for n in cnames if car_prices.get(n, 999.0) < 50]

best_car = "none found"
if len(ccands) > 0:
    car_reviews = get_rating_reviews_for_car_rental(ccands)
    best_car = llm.ask(
        f"Car rental companies in Paris with a price under 50 euros per day: {ccands}. "
        f"Their ratings and reviews: {car_reviews}. Recommend a few of these options, and say which one has the best rating. "
        f"Answer with the company names only, and name the best-rated one."
    )

print("Car rental candidates:", ccands)
print("Recommended car rental:", best_car)
```