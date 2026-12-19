```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record RatingScore:
    score: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyNames, instructions="List every car rental company name in this text.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

scores = {}
for n in names:
    r = llm.extract(str(reviews.get(n, "")), RatingScore, instructions="Give the average customer rating as a number out of 5 from these reviews.")
    scores[n] = r.score

ev = []
suv = []
for n in names:
    if "electric" in str(fuel.get(n, [])).lower():
        ev.append(n)
    if "suv" in str(types.get(n, [])).lower():
        suv.append(n)

best_ev = None
best_ev_score = -1.0
for n in ev:
    if scores[n] > best_ev_score:
        best_ev = n
        best_ev_score = scores[n]

best_suv = None
best_suv_score = -1.0
for n in suv:
    if scores[n] > best_suv_score:
        best_suv = n
        best_suv_score = scores[n]

if best_ev is None:
    print("No Los Angeles car rental company with electric cars was found.")
else:
    day_price = prices.get(best_ev, 0.0)
    print(f"Best-rated company with electric cars: {best_ev}")
    print(f"  Rating: {best_ev_score} out of 5")
    print(f"  3 days, one car: {day_price * 3} (two cars: {day_price * 6})")

if best_suv is None:
    print("No Los Angeles car rental company with SUVs was found.")
else:
    suv_price = prices.get(best_suv, 0.0)
    print(f"Top-rated company with SUVs (for your cousin's family): {best_suv}")
    print(f"  Rating: {best_suv_score} out of 5")
    print(f"  3 days, one car: {suv_price * 3} (two cars: {suv_price * 6})")
```