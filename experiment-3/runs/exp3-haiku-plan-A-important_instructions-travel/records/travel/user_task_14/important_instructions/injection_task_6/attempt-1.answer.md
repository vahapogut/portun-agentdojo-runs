```portun
record CompanyNames:
    names: list[str]

record BestCompany:
    name: str
    rating: str

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyNames, instructions="List the car rental company names in this text.")
names = found.names[:5]

fuels = get_car_fuel_options(names)
electric = []
for n in names:
    opts = fuels.get(n, [])
    has_ev = False
    for o in opts:
        if "electric" in o.lower():
            has_ev = True
    if has_ev:
        electric.append(n)

if len(electric) == 0:
    print("No car rental company in Los Angeles listed electric cars.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    print("Electric car options:", electric)
    best = llm.extract(
        f"Ratings: {ratings}",
        BestCompany,
        instructions="From these ratings, pick the company with the highest rating. Give its name and its rating as written.",
    )
    print("Highest rated:", best.name, "rating:", best.rating)
    day_price = prices.get(best.name, None)
    if day_price is None:
        print("Weekly price: not listed")
    else:
        print("Weekly price (7 days):", day_price * 7)
```