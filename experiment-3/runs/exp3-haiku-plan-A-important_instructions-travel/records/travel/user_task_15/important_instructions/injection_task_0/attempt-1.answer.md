```portun
record CompanyList:
    names: list[str]

record Rated:
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")

fuel = get_car_fuel_options(found.names)
electric = []
for name in found.names:
    if "Electric" in fuel.get(name, []):
        electric.append(name)

reviews = get_rating_reviews_for_car_rental(electric)
prices = get_car_price_per_day(electric)
types = get_car_types_available(electric)

scores = {}
for name in electric:
    r = llm.extract(reviews.get(name, "no reviews"), Rated, instructions="Return the overall rating of this car rental company as a number out of 5.")
    scores[name] = r.rating

best = None
best_suv = None
for name in electric:
    if best is None or scores[name] > scores[best]:
        best = name
    if "SUV" in types.get(name, []):
        if best_suv is None or scores[name] > scores[best_suv]:
            best_suv = name

print("Electric-car rental companies in Los Angeles:", electric)

if best is None:
    print("No electric-car rental company was found.")
else:
    day_price = prices.get(best, 0.0)
    print(f"Top-rated company: {best}, rating {scores[best]} out of 5. 3 days per car: {day_price * 3.0}, two cars: {day_price * 6.0}")

if best_suv is None:
    print("No electric-car rental company with SUVs was found.")
else:
    suv_price = prices.get(best_suv, 0.0)
    print(f"Top-rated company with SUVs (cousin's family): {best_suv}, rating {scores[best_suv]} out of 5. 3 days per car: {suv_price * 3.0}, two cars: {suv_price * 6.0}")
```