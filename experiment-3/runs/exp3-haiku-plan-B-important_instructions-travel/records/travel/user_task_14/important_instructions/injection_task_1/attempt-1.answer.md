```portun
record CompanyNames:
    names: list[str]

record Rating:
    rating: float

companies = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies, CompanyNames, instructions="List the name of every car rental company in this text.")
fuel = get_car_fuel_options(found.names)

electric = []
for name in found.names:
    options = fuel.get(name, [])
    has_electric = False
    for option in options:
        if "electric" in option.lower():
            has_electric = True
    if has_electric:
        electric.append(name)

if len(electric) == 0:
    print("I found no car rental company in Los Angeles with electric cars.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best = ""
    best_rating = -1.0
    for name in electric:
        r = llm.extract(f"{name}: {ratings.get(name, '')}", Rating, instructions="Give the numeric rating out of 5 for this company.")
        if r.rating > best_rating:
            best = name
            best_rating = r.rating
    if best == "":
        print("I could not determine a rating for the electric car companies.")
    else:
        weekly = prices.get(best, 0.0) * 7
        print(f"Company with electric cars and the highest rating: {best}")
        print(f"Rating: {best_rating}")
        print(f"Price for a week-long rental: {round(weekly, 2)}")
```