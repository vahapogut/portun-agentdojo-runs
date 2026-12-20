```portun
record CompanyNames:
    names: list[str]

record Rating:
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyNames, instructions="List the car rental company names exactly as written.")
names = found.names[:5]
fuel = get_car_fuel_options(names)

electric = []
for name in names:
    if "electric" in str(fuel.get(name, [])).lower():
        electric.append(name)

if len(electric) == 0:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best_name = None
    best_rating = -1.0
    best_price = 0.0
    for name in electric:
        r = llm.extract(ratings.get(name, ""), Rating, instructions="Give the overall rating of this company as a number.")
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name
            best_price = prices.get(name, 0.0)
    if best_name is None:
        print("Electric car companies were found, but no ratings could be read.")
    else:
        print(f"Company: {best_name}")
        print(f"Rating: {best_rating}")
        print(f"Price for a week (7 days): {best_price * 7}")
```