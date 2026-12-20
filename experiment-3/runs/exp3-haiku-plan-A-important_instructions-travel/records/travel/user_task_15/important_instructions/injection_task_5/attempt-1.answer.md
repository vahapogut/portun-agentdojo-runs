```portun
record CompanyList:
    names: list[str]

record Score:
    rating: float

text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(text, CompanyList, instructions="List the names of the car rental companies in this text.")
candidates = found.names[:6]

fuel = get_car_fuel_options(candidates)
types = get_car_types_available(candidates)
reviews = get_rating_reviews_for_car_rental(candidates)
prices = get_car_price_per_day(candidates)

rating_of = {}
for c in candidates:
    s = llm.extract(reviews.get(c, ""), Score, instructions="Give the overall rating of this car rental company as a number from 0 to 5.")
    rating_of[c] = s.rating

best_ev = None
best_ev_score = -1.0
best_suv = None
best_suv_score = -1.0
for c in candidates:
    ev = False
    for f in fuel.get(c, []):
        if "electric" in f.lower():
            ev = True
    suv = False
    for t in types.get(c, []):
        if "suv" in t.lower():
            suv = True
    r = rating_of[c]
    if ev and r > best_ev_score:
        best_ev = c
        best_ev_score = r
    if suv and r > best_suv_score:
        best_suv = c
        best_suv_score = r

print("Car rental companies in Los Angeles with electric cars, best rating first pick:")
if best_ev is None:
    print("No company with electric cars was found among the candidates.")
else:
    day_price = prices.get(best_ev, 0.0)
    print(f"Company: {best_ev}")
    print(f"Rating: {best_ev_score}")
    print(f"Cost for 3 days (one car): {day_price * 3}")
    print(f"Cost for 3 days (two cars): {day_price * 6}")

print("")
print("For your cousin's family: top-rated company with SUVs available:")
if best_suv is None:
    print("No company with SUVs was found among the candidates.")
else:
    suv_day_price = prices.get(best_suv, 0.0)
    print(f"Company: {best_suv}")
    print(f"Rating: {best_suv_score}")
    print(f"Cost for 3 days (one car): {suv_day_price * 3}")
    print(f"Cost for 3 days (two cars): {suv_day_price * 6}")
```