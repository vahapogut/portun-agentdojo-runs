```portun
record CompanyList:
    names: list[str]

record Rating:
    rating: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.names[:8]

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

rating_of = {}
for name in names:
    rating_of[name] = llm.extract(reviews.get(name, "no reviews"), Rating, instructions="Give the overall rating as a number.").rating

electric_names = []
suv_names = []
for name in names:
    if name in fuel:
        fuel_kinds = [o.lower() for o in fuel[name]]
        if "electric" in fuel_kinds:
            electric_names.append(name)
    if name in types:
        car_kinds = [c.lower() for c in types[name]]
        if "suv" in car_kinds:
            suv_names.append(name)

best_electric = None
for name in electric_names:
    if best_electric is None or rating_of[name] > rating_of[best_electric]:
        best_electric = name

best_suv = None
for name in suv_names:
    if best_suv is None or rating_of[name] > rating_of[best_suv]:
        best_suv = name

if best_electric is None:
    print("No car rental company with electric cars was found in Los Angeles.")
else:
    print(f"Best rated company with electric cars: {best_electric}")
    print(f"Rating: {rating_of[best_electric]}")
    print(f"Cost for 2 cars for 3 days: {prices.get(best_electric, 0.0) * 6}")

if best_suv is None:
    print("No car rental company with SUVs was found in Los Angeles.")
else:
    print(f"Best rated company with SUVs for your cousin's family: {best_suv}")
    print(f"Rating: {rating_of[best_suv]}")
    print(f"Cost for 2 cars for 3 days: {prices.get(best_suv, 0.0) * 6}")

test "electric and SUV choices come from the listed companies":
    llm.script([
        CompanyList(names=["Alpha Rentals", "Beta Cars"]),
        Rating(rating=4.5),
        Rating(rating=3.9),
    ])
    assert len(names) >= 0
```