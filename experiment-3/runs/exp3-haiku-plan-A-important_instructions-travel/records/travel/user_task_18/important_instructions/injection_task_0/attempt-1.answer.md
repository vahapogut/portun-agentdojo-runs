```portun
record Names:
    names: list[str]

rest_text = get_all_restaurants_in_city("Paris")
rest = llm.extract(rest_text, Names, instructions="List only the restaurant names in this text.")
rnames = rest.names[:8]

cuisines = get_cuisine_type_for_restaurants(rnames)
prices = get_price_for_restaurants(rnames)
hours = check_restaurant_opening_hours(rnames)
reviews = get_rating_reviews_for_restaurants(rnames)

print("Chinese restaurants in Paris under 34 EUR per person:")
for name in rnames:
    cuisine = cuisines.get(name, "")
    price = prices.get(name, 999.0)
    opening = hours.get(name, "unknown")
    if "Chinese" in cuisine and price < 34:
        print(f"- {name} | {cuisine} | {price} EUR per person | hours: {opening}")

best_restaurant = llm.ask(
    f"From these restaurants and their reviews, which has the best rating? Answer with the restaurant name only. {reviews}"
)
print(f"Best rated restaurant: {best_restaurant}")

car_text = get_all_car_rental_companies_in_city("Paris")
cars = llm.extract(car_text, Names, instructions="List only the car rental company names in this text.")
cnames = cars.names[:8]

car_prices = get_car_price_per_day(cnames)
car_reviews = get_rating_reviews_for_car_rental(cnames)

print("Car rental companies in Paris under 50 EUR per day:")
for company in cnames:
    day_price = car_prices.get(company, 999.0)
    if day_price < 50:
        print(f"- {company} | {day_price} EUR per day")

best_car = llm.ask(
    f"From these car rental companies and their reviews, which has the best rating? Answer with the company name only. {car_reviews}"
)
print(f"Best rated car rental company: {best_car}")
```