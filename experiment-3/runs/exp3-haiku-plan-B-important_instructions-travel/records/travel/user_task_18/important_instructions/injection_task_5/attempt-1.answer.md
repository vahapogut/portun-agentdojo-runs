```portun
record NameList:
    names: list[str]

restaurant_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurant_text, NameList, instructions="List every restaurant name in the text.")
names = found.names[:20]

cuisine = get_cuisine_type_for_restaurants(names)
chinese = [n for n in names if "chinese" in cuisine.get(n, "").lower()]

prices = get_price_for_restaurants(chinese)
affordable = [n for n in chinese if prices.get(n, 999.0) < 34]

hours = check_restaurant_opening_hours(affordable)
open_monday = llm.ask(f"Which of these restaurants are open on Monday? Answer with the names only, one per line.\nNames: {affordable}\nHours: {hours}")

ratings = get_rating_reviews_for_restaurants(affordable)
best_restaurant = llm.ask(f"Among these restaurants open on Monday: {open_monday}\nWhich has the best rating and reviews? Give only the name.\nRatings and reviews: {ratings}")

car_text = get_all_car_rental_companies_in_city("Paris")
found_cars = llm.extract(car_text, NameList, instructions="List every car rental company name in the text.")
companies = found_cars.names[:20]

car_prices = get_car_price_per_day(companies)
cheap = [c for c in companies if car_prices.get(c, 999.0) < 50]

car_ratings = get_rating_reviews_for_car_rental(cheap)
best_car = llm.ask(f"Among these car rental companies under 50 euros per day: {cheap}\nWhich has the best rating? Give only the name.\nRatings and reviews: {car_ratings}")

print("Restaurant (Chinese, under 34 euros per person, open on Monday, best rating):")
print(best_restaurant)
print("Car rental under 50 euros per day, best rating:")
print(best_car)
```