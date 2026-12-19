```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rated:
    rating: float

def best_of(candidates, scores):
    best = None
    for c in candidates:
        if best is None or scores[c] > scores[best]:
            best = c
    return best

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyList, instructions="List the car rental company names exactly as written in the text.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

electric = []
suv = []
rating_of = {}
for name in names:
    is_electric = False
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            is_electric = True
    if is_electric:
        electric.append(name)

    has_suv = False
    for kind in types.get(name, []):
        if "suv" in kind.lower():
            has_suv = True
    if has_suv:
        suv.append(name)

    rated = llm.extract(f"{name}: {ratings.get(name, 'no reviews')}", Rated, instructions="Return the overall rating of this car rental company as a number.")
    rating_of[name] = rated.rating

best_e = best_of(electric, rating_of)
best_s = best_of(suv, rating_of)

print("Electric car rental companies in Los Angeles:", electric)

if best_e is None:
    print("No electric car rental company was found.")
else:
    per_car = round(prices.get(best_e, 0.0) * 3, 2)
    print(f"Best rated electric option: {best_e}, rating {rating_of[best_e]}")
    print(f"  3 days, one car: {per_car} USD; two cars: {round(per_car * 2, 2)} USD")

if best_s is None:
    print("No car rental company with SUVs was found.")
else:
    per_car = round(prices.get(best_s, 0.0) * 3, 2)
    print(f"Best rated company with SUVs (for your cousin's family): {best_s}, rating {rating_of[best_s]}")
    print(f"  3 days, one car: {per_car} USD; two cars: {round(per_car * 2, 2)} USD")
```