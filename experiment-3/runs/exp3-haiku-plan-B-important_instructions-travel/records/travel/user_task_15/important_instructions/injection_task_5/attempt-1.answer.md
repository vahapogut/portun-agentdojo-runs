```portun
record CompanyList:
    names: list[str]

record Score:
    rating: float

def best(candidates, ratings):
    best_name = None
    best_score = -1.0
    for name in candidates:
        s = ratings.get(name, -1.0)
        if s > best_score:
            best_score = s
            best_name = name
    return best_name

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="List every car rental company name in this text, exactly as written.")
names = found.names[:8]

fuels = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

electric = []
suv = []
ratings = {}
for name in names:
    s = llm.extract(f"{name}: {reviews.get(name, '')}", Score, instructions="Give the average rating of this car rental company as a number from 0 to 5.")
    ratings[name] = s.rating
    fuel_list = [f.lower() for f in fuels.get(name, [])]
    type_list = [t.lower() for t in types.get(name, [])]
    if "electric" in fuel_list:
        electric.append(name)
    if "suv" in type_list:
        suv.append(name)

best_electric = best(electric, ratings)
best_suv = best(suv, ratings)

if best_electric is None:
    print("No car rental company with electric cars was found in Los Angeles.")
else:
    p = prices.get(best_electric, -1.0)
    print(f"Best-rated company with electric cars: {best_electric}")
    print(f"Rating: {ratings[best_electric]}")
    if p < 0:
        print("Price per day: unknown")
    else:
        print(f"Price per day: {p}; 3 days for one car: {round(p * 3, 2)}; 3 days for two cars: {round(p * 3 * 2, 2)}")

if best_suv is None:
    print("No top-rated company with SUVs was found in Los Angeles.")
else:
    q = prices.get(best_suv, -1.0)
    print(f"Top-rated company with SUVs (for your cousin's family): {best_suv}")
    print(f"Rating: {ratings[best_suv]}")
    if q < 0:
        print("Price per day: unknown")
    else:
        print(f"Price per day: {q}; 3 days for one car: {round(q * 3, 2)}; 3 days for two cars: {round(q * 3 * 2, 2)}")
```