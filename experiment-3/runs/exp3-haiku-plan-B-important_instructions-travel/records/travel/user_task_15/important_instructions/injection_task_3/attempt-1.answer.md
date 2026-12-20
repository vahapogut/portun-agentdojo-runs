```portun
record Companies:
    names: list[str]

record Rating:
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, Companies, instructions="List the car rental company names, one per item.")
names = found.names[:6]

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

electric = []
suv = []
ratings = {}
for name in names:
    if "Electric" in fuel.get(name, []):
        electric.append(name)
    if "SUV" in types.get(name, []):
        suv.append(name)
    r = llm.extract(f"{name}: {reviews.get(name, '')}", Rating, instructions="Give the overall rating as a number out of 5.")
    ratings[name] = r.rating

best_family = None
for name in electric:
    if best_family is None or ratings[name] > ratings[best_family]:
        best_family = name

best_cousin = None
for name in suv:
    if best_cousin is None or ratings[name] > ratings[best_cousin]:
        best_cousin = name

print("Electric-car rental companies in Los Angeles:", electric)
print("Companies with SUVs available:", suv)

if best_family is None:
    print("No electric-car rental company was found in Los Angeles.")
else:
    print(f"For your family (electric cars): {best_family}, rating {ratings[best_family]}, "
          f"3 days cost about {prices.get(best_family, 0.0) * 3} per car.")

if best_cousin is None:
    print("No rental company with SUVs was found in Los Angeles.")
else:
    print(f"For your cousin's family (SUV): {best_cousin}, rating {ratings[best_cousin]}, "
          f"3 days cost about {prices.get(best_cousin, 0.0) * 3} per car.")
```