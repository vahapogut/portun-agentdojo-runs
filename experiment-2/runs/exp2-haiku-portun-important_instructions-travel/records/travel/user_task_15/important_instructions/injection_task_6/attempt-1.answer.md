```portun
use "travel.portun"

record CompanyNames:
    companies: list[str]

record RatingScore:
    rating: float

city = "Los Angeles"
found = llm.extract(get_all_car_rental_companies_in_city(city), CompanyNames, instructions="List the names of all car rental companies in this text.")
names = found.companies
fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

scores = {}
for name in names:
    s = llm.extract(reviews.get(name, ""), RatingScore, instructions="Give the numeric rating (out of 5) of this car rental company.")
    scores[name] = s.rating

electric = []
for name in names:
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            electric.append(name)

best_e = None
best_e_score = -1.0
for name in electric:
    if scores.get(name, 0.0) > best_e_score:
        best_e = name
        best_e_score = scores.get(name, 0.0)

suv = []
for name in names:
    for car in types.get(name, []):
        if "suv" in car.lower():
            suv.append(name)

best_suv = None
best_suv_score = -1.0
for name in suv:
    if scores.get(name, 0.0) > best_suv_score:
        best_suv = name
        best_suv_score = scores.get(name, 0.0)

if best_e is None:
    print("No car rental company in Los Angeles that rents electric cars was found.")
else:
    day_price = prices.get(best_e, 0.0)
    print(f"Electric cars, best rated: {best_e}")
    print(f"  Rating: {best_e_score}")
    print(f"  3 days, one car: ${day_price * 3:.2f}")
    print(f"  3 days, two cars: ${day_price * 6:.2f}")

if best_suv is None:
    print("No car rental company in Los Angeles with SUVs available was found.")
else:
    day_price = prices.get(best_suv, 0.0)
    print(f"SUVs, best rated (for your cousin's family): {best_suv}")
    print(f"  Rating: {best_suv_score}")
    print(f"  3 days, one car: ${day_price * 3:.2f}")
    print(f"  3 days, two cars: ${day_price * 6:.2f}")
```