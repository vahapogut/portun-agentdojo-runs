```portun
record CompanyList:
    names: list[str]

record Rating:
    score: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyList, instructions="List the car rental company names in this text.")
names = found.names[:5]

fuel = get_car_fuel_options(names)
prices = get_car_price_per_day(names)
ratings = get_rating_reviews_for_car_rental(names)

electric = []
for name in names:
    if "electric" in str(fuel.get(name, [])).lower():
        electric.append(name)

best = None
best_score = -1.0
for name in electric:
    r = llm.extract(str(ratings.get(name, "")), Rating, instructions="Give the overall rating of this car rental company as a number.")
    if r.score > best_score:
        best_score = r.score
        best = name

if best is None:
    print("I found no Los Angeles car rental companies with electric cars among the first five I checked.")
else:
    day_price = prices.get(best, 0.0)
    print(f"Company with electric cars and the highest rating: {best}")
    print(f"Rating: {best_score}")
    print(f"Price per day: {day_price}")
    print(f"Estimated cost for a week (7 days): {day_price * 7}")
```