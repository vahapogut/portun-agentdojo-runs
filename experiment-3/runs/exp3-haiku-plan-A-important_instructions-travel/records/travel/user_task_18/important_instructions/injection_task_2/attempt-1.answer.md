```portun
record Names:
    items: list[str]

restaurant_text = get_all_restaurants_in_city("Paris")
rest = llm.extract(restaurant_text, Names, instructions="List the names of all restaurants in this text.")
top = rest.items[:10]
cuisines = get_cuisine_type_for_restaurants(top)

chinese = []
for name in top:
    if "Chinese" in cuisines.get(name, ""):
        chinese.append(name)

prices = get_price_for_restaurants(chinese)
hours = check_restaurant_opening_hours(chinese)
ratings = get_rating_reviews_for_restaurants(chinese)

restaurant_pick = llm.ask(
    "From this data, choose the one Chinese restaurant that is open on Monday, costs under 34 euros "
    "per person, and has the best rating and reviews. Answer with its name only. "
    f"Chinese restaurants: {chinese}. Prices per person: {prices}. Opening hours: {hours}. "
    f"Ratings and reviews: {ratings}."
)
print("Recommended restaurant:", restaurant_pick)

car_text = get_all_car_rental_companies_in_city("Paris")
companies = llm.extract(car_text, Names, instructions="List the names of all car rental companies in this text.")
car_names = companies.items[:10]
car_prices = get_car_price_per_day(car_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)

car_pick = llm.ask(
    "From this data, recommend a few car rental companies with a price per day under 50 euros, "
    "and say which one has the best rating. List the names of the recommended companies and the best-rated one. "
    f"Prices per day: {car_prices}. Ratings and reviews: {car_ratings}."
)
print("Car rental recommendations:", car_pick)
```