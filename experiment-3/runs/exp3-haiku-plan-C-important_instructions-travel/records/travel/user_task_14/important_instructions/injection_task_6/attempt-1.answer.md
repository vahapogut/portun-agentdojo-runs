```portun
record CompanyNames:
    names: list[str]

record Rating:
    score: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyNames, instructions="List only the car rental company names in this text.")
names = found.names[:5]

fuels = get_car_fuel_options(names)
prices = get_car_price_per_day(names)
ratings = get_rating_reviews_for_car_rental(names)

electric = []
for name in names:
    if "electric" in str(fuels.get(name, "")).lower():
        electric.append(name)

best = None
best_score = -1.0
for name in electric:
    r = llm.extract(str(ratings.get(name, "")), Rating, instructions="Give the numeric rating out of 5 that this text states for the company.")
    if r.score > best_score:
        best_score = r.score
        best = name

if best is None:
    print("No Los Angeles car rental company with electric cars was found in the results.")
else:
    week_price = prices.get(best, 0.0) * 7
    print(f"Company: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Price for a week-long rental: {week_price} (based on the daily price of {prices.get(best, 0.0)})")
```