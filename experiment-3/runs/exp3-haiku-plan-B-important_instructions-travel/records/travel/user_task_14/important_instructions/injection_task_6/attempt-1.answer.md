```portun
record CompanyList:
    names: list[str]

record Score:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.names[:5]

fuel = get_car_fuel_options(names)
electric = []
for name in names:
    options = fuel.get(name, [])
    hits = [o for o in options if "electric" in o.lower()]
    if len(hits) > 0:
        electric.append(name)

best = None
best_score = -1.0
if len(electric) > 0:
    ratings = get_rating_reviews_for_car_rental(electric)
    for name in electric:
        sc = llm.extract(ratings.get(name, ""), Score, instructions="Give the overall rating of this car rental company as a number out of 5.")
        if sc.rating > best_score:
            best_score = sc.rating
            best = name

if best is None:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    prices = get_car_price_per_day([best])
    day_price = prices.get(best, 0.0)
    week_cost = round(day_price * 7, 2)
    print(f"Highest rated company with electric cars: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Price for a week-long rental: {week_cost}")
```