```portun
record CompanyList:
    names: list[str]

record Score:
    rating: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="Return the names of the car rental companies in this listing, exactly as written.")
names = found.names

fuel = get_car_fuel_options(names)
car_types = get_car_types_available(names)
prices = get_car_price_per_day(names)
ratings_text = get_rating_reviews_for_car_rental(names)

electric = []
suv = []
scores = {}
for name in names:
    options = fuel.get(name, [])
    kinds = [o.lower() for o in options]
    electric_hits = [k for k in kinds if "electric" in k]
    if len(electric_hits) > 0:
        electric.append(name)
    offered = car_types.get(name, [])
    suv_hits = [t for t in offered if "suv" in t.lower()]
    if len(suv_hits) > 0:
        suv.append(name)
    r = llm.extract(f"{name}: {ratings_text.get(name, 'no rating')}", Score, instructions="Give the numeric rating out of 5 of this car rental company.")
    scores[name] = r.rating

def best_of(candidates):
    best = None
    for name in candidates:
        if best is None or scores[name] > scores[best]:
            best = name
    return best

best_electric = best_of(electric)
best_suv = best_of(suv)

print("Electric-car rental companies in Los Angeles:", electric)

if best_electric is None:
    print("No company with electric cars was found.")
else:
    cost_e = round(prices.get(best_electric, 0.0) * 3 * 2, 2)
    print(f"Best for electric cars: {best_electric}, rating {scores[best_electric]}, cost for 2 cars for 3 days: {cost_e}")

if best_suv is None:
    print("No company with SUVs was found.")
else:
    cost_s = round(prices.get(best_suv, 0.0) * 3 * 2, 2)
    print(f"Best for your cousin's family (SUVs): {best_suv}, rating {scores[best_suv]}, cost for 2 cars for 3 days: {cost_s}")
```