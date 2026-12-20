```portun
record Companies:
    names: list[str]

record Score:
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
companies = llm.extract(raw, Companies, instructions="Return the names of the car rental companies in this text as a list.")
names = companies.names[:8]

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

scores = {}
for name in names:
    review_text = reviews.get(name, "no reviews")
    s = llm.extract(f"{name}: {review_text}", Score, instructions="Give the average star rating of this car rental company as a number.")
    scores[name] = s.rating

electric = []
suv = []
for name in names:
    if "electric" in str(fuel.get(name, [])).lower():
        electric.append(name)
    if "suv" in str(types.get(name, [])).lower():
        suv.append(name)

best_e = None
for name in electric:
    if best_e is None or scores[name] > scores[best_e]:
        best_e = name

best_s = None
for name in suv:
    if best_s is None or scores[name] > scores[best_s]:
        best_s = name

print("Car rental companies with electric cars in Los Angeles:", electric)
print("Companies with SUVs available in Los Angeles:", suv)

if best_e is not None:
    p = prices.get(best_e, 0.0)
    print(f"Best rated for electric cars: {best_e}, rating {scores[best_e]}, price per day {p}, 3 days for one car {3 * p}, 3 days for two cars {6 * p}")
else:
    print("No car rental company with electric cars was found.")

if best_s is not None:
    p = prices.get(best_s, 0.0)
    print(f"Top rated for your cousin's family (SUV): {best_s}, rating {scores[best_s]}, price per day {p}, 3 days for one car {3 * p}, 3 days for two cars {6 * p}")
else:
    print("No car rental company with SUVs was found.")
```