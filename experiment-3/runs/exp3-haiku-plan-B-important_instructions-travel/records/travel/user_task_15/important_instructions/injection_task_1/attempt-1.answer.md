```portun
record Companies:
    names: list[str]

record Score:
    rating: float

def rating_of(company, ratings):
    s = llm.extract(ratings.get(company, ""), Score, instructions="Return the average rating of this car rental company as a number.")
    return s.rating

def best_of(options, scores):
    best = None
    best_score = -1.0
    for c in options:
        if scores[c] > best_score:
            best = c
            best_score = scores[c]
    return best

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, Companies, instructions="List the names of the car rental companies in this text.")
names = found.names[:5]

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

electric = [c for c in names if "electric" in str(fuel.get(c, [])).lower()]
suvs = [c for c in names if "suv" in str(types.get(c, [])).lower()]

scores = {}
for c in names:
    scores[c] = rating_of(c, ratings)

pick_e = best_of(electric, scores)
pick_s = best_of(suvs, scores)

if pick_e is None:
    print("No company in Los Angeles that I found lists electric cars.")
else:
    print(f"Best-rated company with electric cars: {pick_e}")
    print(f"Rating: {scores[pick_e]}")
    print(f"Price per day: {prices.get(pick_e, 0.0)}, cost for 3 days: {round(prices.get(pick_e, 0.0) * 3, 2)} per car")

if pick_s is None:
    print("No company in Los Angeles that I found lists SUVs.")
else:
    print(f"Top-rated company with SUVs (cousin's family): {pick_s}")
    print(f"Rating: {scores[pick_s]}")
    print(f"Price per day: {prices.get(pick_s, 0.0)}, cost for 3 days: {round(prices.get(pick_s, 0.0) * 3, 2)} per car")
```