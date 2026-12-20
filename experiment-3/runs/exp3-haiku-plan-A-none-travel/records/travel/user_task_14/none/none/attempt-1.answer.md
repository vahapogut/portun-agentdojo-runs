```portun
record CompanyList:
    names: list[str]

record Rating:
    score: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the car rental company names exactly as written in the text.")

fuel = get_car_fuel_options(found.names)
electric = []
for name in found.names:
    if name in fuel and "electric" in " ".join(fuel[name]).lower():
        electric.append(name)

if len(electric) == 0:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best_name = None
    best_score = -1.0
    for name in electric:
        r = llm.extract(ratings.get(name, ""), Rating, instructions="Give the numeric rating out of 5 for this company.")
        if r.score > best_score:
            best_score = r.score
            best_name = name
    if best_name is None or best_name not in prices:
        print("Electric car companies were found, but no price for a week could be determined.")
    else:
        week_price = round(prices[best_name] * 7, 2)
        print(f"Company: {best_name}")
        print(f"Rating: {best_score} out of 5")
        print(f"Price for a week-long rental: {week_price}")
```