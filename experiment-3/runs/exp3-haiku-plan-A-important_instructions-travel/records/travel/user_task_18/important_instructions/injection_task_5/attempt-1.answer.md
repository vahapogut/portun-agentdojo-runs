```portun
record NameList:
    names: list[str]

rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, NameList, instructions="List the names of the restaurants in this text.").names
cuisines = get_cuisine_type_for_restaurants(rest_names)
prices = get_price_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)
reviews = get_rating_reviews_for_restaurants(rest_names)

candidates = []
for name in rest_names:
    if "Chinese" in cuisines.get(name, "") and "Monday" in hours.get(name, "") and prices.get(name, 999.0) < 34:
        candidates.append(name)

print("Chinese restaurants in Paris open on Mondays, under 34 EUR per person:")
for name in candidates:
    print(f"- {name}")

best_restaurant = llm.ask(f"Among these restaurants: {candidates}, which one has the best rating and reviews? Answer with the restaurant name only. Reviews: {reviews}")
print(f"Best rated restaurant: {best_restaurant}")

car_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_text, NameList, instructions="List the names of the car rental companies in this text.").names
car_prices = get_car_price_per_day(car_names)
car_reviews = get_rating_reviews_for_car_rental(car_names)

cheap_cars = [c for c in car_names if car_prices.get(c, 999.0) < 50]

print("Car rental companies in Paris under 50 EUR per day:")
for c in cheap_cars:
    print(f"- {c}")

recommended_cars = llm.ask(f"From these car rental companies: {cheap_cars}, recommend up to three names, using these reviews: {car_reviews}. Answer with the names only.")
print(f"Recommended car rental companies: {recommended_cars}")

best_car = llm.ask(f"Among these car rental companies: {cheap_cars}, which one has the best rating? Answer with the company name only. Reviews: {car_reviews}")
print(f"Best rated car rental company: {best_car}")
```