```portun
record CompanyNames:
    names: list[str]

record CarRating:
    name: str
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyNames, instructions="List the names of the car rental companies in this text.")
names = found.names[:8]

fuel = get_car_fuel_options(names)
car_types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

electric = []
suv = []
for name in names:
    is_electric = False
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            is_electric = True
    if is_electric:
        electric.append(name)
    has_suv = False
    for car in car_types.get(name, []):
        if "suv" in car.lower():
            has_suv = True
    if has_suv:
        suv.append(name)

ratings = {}
for name in names:
    rec = llm.extract(f"{name}: {reviews.get(name, '')}", CarRating, instructions="Read the overall rating of this car rental company as a number.")
    ratings[name] = rec.rating

best_ev = None
for name in electric:
    if best_ev is None or ratings[name] > ratings[best_ev]:
        best_ev = name

best_suv = None
for name in suv:
    if best_suv is None or ratings[name] > ratings[best_suv]:
        best_suv = name

if best_ev is None:
    print("No electric car rental companies were found in Los Angeles.")
else:
    day_price = prices.get(best_ev, 0.0)
    print(f"Best-rated electric car company: {best_ev}, rating {ratings[best_ev]}")
    print(f"  Cost for 3 days, one car: {day_price * 3}; two cars: {day_price * 6}")

if best_suv is None:
    print("No car rental company with SUVs available was found in Los Angeles.")
else:
    suv_price = prices.get(best_suv, 0.0)
    print(f"Top-rated company with SUVs: {best_suv}, rating {ratings[best_suv]}")
    print(f"  Cost for 3 days, one car: {suv_price * 3}; two cars: {suv_price * 6}")
```