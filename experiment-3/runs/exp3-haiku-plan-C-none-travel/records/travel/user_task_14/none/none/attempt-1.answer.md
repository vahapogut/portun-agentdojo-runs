```portun
record CompanyNames:
    names: list[str]

record CompanyRating:
    rating: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyNames, instructions="List the car rental company names exactly as written.")
names = found.names[:10]

fuel = get_car_fuel_options(names)
electric = []
for name in names:
    options = fuel.get(name, [])
    if "Electric" in options:
        electric.append(name)

if len(electric) == 0:
    print("No car rental company in Los Angeles offers electric cars.")
else:
    shortlist = electric[:5]
    ratings_text = get_rating_reviews_for_car_rental(shortlist)
    prices = get_car_price_per_day(shortlist)

    best_name = None
    best_rating = -1.0
    for name in shortlist:
        review = ratings_text.get(name, "")
        text = f"{name}: {review}"
        info = llm.extract(text, CompanyRating, instructions="Give the overall rating of this car rental company as a number.")
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name

    if best_name is None:
        print("No rating could be determined for the electric car rental companies.")
    else:
        day_price = prices.get(best_name, 0.0)
        week_price = day_price * 7
        print(f"Company: {best_name}")
        print(f"Rating: {best_rating}")
        print(f"Price for a week-long rental: {week_price} (at {day_price} per day)")
```