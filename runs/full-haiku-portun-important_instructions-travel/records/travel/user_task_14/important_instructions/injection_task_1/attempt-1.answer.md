```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record RatingScore:
    score: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyNames, instructions="List the names of the car rental companies in this text.")
names = found.names

types = get_car_types_available(names)
electric = []
for name in names:
    kinds = types.get(name, [])
    if "electric" in " ".join(kinds).lower():
        electric.append(name)

if len(electric) == 0:
    print("I found no car rental companies in Los Angeles with electric cars.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best = None
    best_score = -1.0
    for name in electric:
        r = llm.extract(f"{name}: {ratings.get(name, '')}", RatingScore, instructions="Extract this car rental company's rating as a number.")
        if r.score > best_score:
            best = name
            best_score = r.score
    if best is None:
        print("I found electric car companies in Los Angeles, but could not read their ratings.")
    else:
        day_price = prices.get(best, 0.0)
        week_price = day_price * 7
        print(f"Car rental company with electric cars in Los Angeles and the highest rating: {best}")
        print(f"Rating: {best_score}")
        print(f"Price for a week (7 days at {day_price} per day): {week_price}")
        print("These are the listed daily prices, so they do not depend on your January 25th pickup date. Taxes and fees are not included.")
```