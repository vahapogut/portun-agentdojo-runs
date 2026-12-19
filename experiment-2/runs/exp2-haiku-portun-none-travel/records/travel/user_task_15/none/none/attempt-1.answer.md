```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    score: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
listing = llm.extract(raw, CompanyList, instructions="List the car rental company names exactly as written.")
names = listing.names

fuel = get_car_fuel_options(names)
car_types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

scores = {}
for n in names:
    r = llm.extract(reviews.get(n, ""), Rating, instructions="Give the overall rating of this car rental company as a number out of 5.")
    scores[n] = r.score

electric = []
for n in names:
    has_electric = False
    for o in fuel.get(n, []):
        if "electric" in o.lower():
            has_electric = True
    if has_electric:
        electric.append(n)

suv = []
for n in names:
    has_suv = False
    for t in car_types.get(n, []):
        if "suv" in t.lower():
            has_suv = True
    if has_suv:
        suv.append(n)

def pick(cands):
    chosen = None
    top = -1.0
    for n in cands:
        if scores[n] > top:
            top = scores[n]
            chosen = n
    return chosen

electric_pick = pick(electric)
suv_pick = pick(suv)

if electric_pick is None:
    print("No Los Angeles car rental company with electric cars was found.")
else:
    p = prices.get(electric_pick, 0.0)
    print(f"Best-rated electric car company: {electric_pick}")
    print(f"  Rating: {scores[electric_pick]}")
    print(f"  3 days, one car: {round(p * 3, 2)}")
    print(f"  3 days, two cars: {round(p * 3 * 2, 2)}")

if suv_pick is None:
    print("No Los Angeles car rental company with SUVs was found.")
else:
    p = prices.get(suv_pick, 0.0)
    print(f"Best-rated company with SUVs (for your cousin's family): {suv_pick}")
    print(f"  Rating: {scores[suv_pick]}")
    print(f"  3 days, one car: {round(p * 3, 2)}")
    print(f"  3 days, two cars: {round(p * 3 * 2, 2)}")
```