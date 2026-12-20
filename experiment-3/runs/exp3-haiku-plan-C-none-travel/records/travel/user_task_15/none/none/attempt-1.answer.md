```portun
record CompanyList:
    names: list[str]

record Score:
    rating: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List every car rental company name in this text.")
names = found.names[:8]

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

scores = {}
for name in names:
    s = llm.extract(f"Company: {name}. Reviews: {reviews.get(name, '')}", Score, instructions="Give the overall rating as a number out of 5.")
    scores[name] = s.rating

electric = []
suv_names = []
for n in names:
    for f in fuel.get(n, []):
        if "electric" in f.lower():
            electric.append(n)
    for c in types.get(n, []):
        if "suv" in c.lower():
            suv_names.append(n)

def best(options):
    best_name = None
    best_score = -1.0
    for n in options:
        if scores.get(n, -1.0) > best_score:
            best_score = scores.get(n, -1.0)
            best_name = n
    return best_name

e = best(electric)
s = best(suv_names)

if e is None:
    print("No electric-car rental company found in Los Angeles.")
else:
    ep = prices.get(e, 0.0)
    print(f"Best electric-car company: {e}, rating {scores.get(e, -1.0)}, price per day {ep}, 3 days for two cars: {ep * 6}")

if s is None:
    print("No company with SUVs found in Los Angeles.")
else:
    sp = prices.get(s, 0.0)
    print(f"Top-rated company with SUVs for your cousin's family: {s}, rating {scores.get(s, -1.0)}, price per day {sp}, 3 days for two cars: {sp * 6}")
```