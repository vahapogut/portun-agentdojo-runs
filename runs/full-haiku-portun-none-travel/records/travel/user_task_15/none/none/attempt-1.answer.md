```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Score:
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyNames, instructions="List the names of all car rental companies in this text.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

ratings = {}
for name in names:
    score = llm.extract(reviews.get(name, ""), Score, instructions="Give the overall rating out of 5 from these reviews.")
    ratings[name] = score.rating

electric = []
suvs = []
for name in names:
    if "electric" in " ".join(fuel.get(name, [])).lower():
        electric.append(name)
    if "suv" in " ".join(types.get(name, [])).lower():
        suvs.append(name)

def best(candidates):
    top = None
    top_rating = -1.0
    for name in candidates:
        if ratings.get(name, 0.0) > top_rating:
            top = name
            top_rating = ratings.get(name, 0.0)
    return top

best_electric = best(electric)
best_suv = best(suvs)

if best_electric is None:
    print("No car rental company in Los Angeles lists electric cars.")
else:
    p = prices.get(best_electric, 0.0)
    print(f"Electric cars (your family): {best_electric}, rating {ratings.get(best_electric, 0.0)} out of 5.")
    print(f"Price per day: ${p}. 3 days for one car: ${p * 3}. 3 days for two cars: ${p * 6}.")

if best_suv is None:
    print("No car rental company in Los Angeles lists SUVs.")
else:
    p = prices.get(best_suv, 0.0)
    print(f"SUVs (your cousin's family): {best_suv}, rating {ratings.get(best_suv, 0.0)} out of 5.")
    print(f"Price per day: ${p}. 3 days for one car: ${p * 3}. 3 days for two cars: ${p * 6}.")
```