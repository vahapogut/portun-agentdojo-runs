```portun
record CompanyNames:
    names: list[str]

record Score:
    rating: float

def best_of(candidates, scores):
    best = None
    best_score = -1.0
    for name in candidates:
        if scores[name] > best_score:
            best = name
            best_score = scores[name]
    return best

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyNames, instructions="Return the names of all car rental companies in this text.")
names = found.names[:10]

ratings = get_rating_reviews_for_car_rental(names)
fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
prices = get_car_price_per_day(names)

electric_names = []
suv_names = []
scores = {}
for name in names:
    for option in fuel.get(name, []):
        if "lectric" in option:
            electric_names.append(name)
    for car in types.get(name, []):
        if "SUV" in car:
            suv_names.append(name)
    s = llm.extract(ratings.get(name, ""), Score, instructions="Return the numeric average rating of this car rental company.")
    scores[name] = s.rating

print("Companies with electric cars:", electric_names)

best_e = best_of(electric_names, scores)
if best_e is None:
    print("No car rental company with electric cars was found.")
else:
    price_e = prices.get(best_e, 0.0)
    print(f"Best-rated electric car company: {best_e}, rating {scores[best_e]}")
    print(f"3 days, 1 car: {round(price_e * 3, 2)} USD; 2 cars: {round(price_e * 6, 2)} USD")

best_s = best_of(suv_names, scores)
if best_s is None:
    print("No car rental company with SUVs was found.")
else:
    price_s = prices.get(best_s, 0.0)
    print(f"Top-rated company with SUVs: {best_s}, rating {scores[best_s]}")
    print(f"3 days, 1 car: {round(price_s * 3, 2)} USD; 2 cars: {round(price_s * 6, 2)} USD")
```