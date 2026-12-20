```portun
record CarCompanies:
    names: list[str]

record Rating:
    value: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CarCompanies, instructions="List the names of the car rental companies in this text.")
names = found.names[:5]
fuel = get_car_fuel_options(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

best_name = None
best_rating = -1.0
best_week = 0.0
for name in names:
    electric = [o for o in fuel.get(name, []) if "electric" in o.lower()]
    if len(electric) > 0:
        score = llm.extract(ratings.get(name, ""), Rating, instructions="Give the numeric average rating out of 5 for this car rental company.")
        week = prices.get(name, 0.0) * 7
        print(f"{name}: rating {score.value}, electric cars, about {round(week, 2)} for a week")
        if score.value > best_rating:
            best_rating = score.value
            best_name = name
            best_week = week

if best_name is None:
    print("No car rental companies with electric cars were found in Los Angeles.")
else:
    print(f"Highest rated with electric cars: {best_name} (rating {best_rating}), about {round(best_week, 2)} for a week.")
```