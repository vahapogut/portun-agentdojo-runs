```portun
record Names:
    names: list[str]

record Score:
    rating: float

def has_word(options, word):
    for o in options:
        if word in o.lower():
            return True
    return False

def best_of(candidates, scores):
    best = None
    best_score = -1.0
    for c in candidates:
        s = scores.get(c, -1.0)
        if s > best_score:
            best = c
            best_score = s
    return best

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
names = llm.extract(companies_text, Names, instructions="List the names of the car rental companies.").names[:10]

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
prices = get_car_price_per_day(names)
ratings = get_rating_reviews_for_car_rental(names)

electric = []
suv = []
for n in names:
    if has_word(fuel.get(n, []), "electric"):
        electric.append(n)
    if has_word(types.get(n, []), "suv"):
        suv.append(n)

scores = {}
for n in names:
    if n in electric or n in suv:
        s = llm.extract(f"Rating and reviews: {ratings.get(n, 'none')}", Score, instructions="Give the numeric rating out of 5 as a float.")
        scores[n] = s.rating

best_electric = best_of(electric, scores)
best_suv = best_of(suv, scores)

print("Electric car rental companies in Los Angeles:", electric)
print("Car rental companies with SUVs in Los Angeles:", suv)

if best_electric is not None:
    print(f"Best rated electric-car company: {best_electric}, rating {scores.get(best_electric, -1.0)}")
    print(f"3-day cost for one car: {prices.get(best_electric, 0.0) * 3}")

if best_suv is not None:
    print(f"Top-rated company with SUVs (cousin's family): {best_suv}, rating {scores.get(best_suv, -1.0)}")
    print(f"3-day cost for one car: {prices.get(best_suv, 0.0) * 3}")
```