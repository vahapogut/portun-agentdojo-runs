```portun
record Companies:
    names: list[str]

record CarRating:
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, Companies, instructions="List the names of the car rental companies in this text.")
names = found.names

fuel = get_car_fuel_options(names)
electric = []
for name in names:
    if name in fuel:
        has_electric = False
        for option in fuel[name]:
            if "electric" in option.lower():
                has_electric = True
        if has_electric:
            electric.append(name)

if len(electric) == 0:
    print("No car rental companies in Los Angeles with electric cars were found.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    best = None
    best_rating = -1.0
    for name in electric:
        if name in ratings:
            r = llm.extract(ratings[name], CarRating, instructions="Give the numeric rating out of 5 for this car rental company.")
            if r.rating > best_rating:
                best_rating = r.rating
                best = name

    if best is None:
        print("Electric car companies were found, but no ratings could be read.")
    else:
        print(f"Electric car companies in Los Angeles: {', '.join(electric)}")
        print(f"Highest rated: {best} (rating {best_rating})")
        prices = get_car_price_per_day(electric)
        if best in prices:
            week = prices[best] * 7
            print(f"Estimated price for a week-long rental: ${round(week, 2)}")
        else:
            print("The price for a week-long rental could not be found.")
```