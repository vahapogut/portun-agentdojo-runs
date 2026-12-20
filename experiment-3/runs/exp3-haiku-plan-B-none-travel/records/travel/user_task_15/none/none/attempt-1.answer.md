```portun
record CompanyList:
    names: list[str]

record Score:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
listed = llm.extract(companies_text, CompanyList, instructions="List the car rental company names in this text.")

fuel = get_car_fuel_options(listed.names)
electric = []
for name in listed.names:
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            electric.append(name)
            break

ratings_text = get_rating_reviews_for_car_rental(electric)
types = get_car_types_available(electric)

scores = {}
suv = []
for name in electric:
    r = llm.extract(f'{name}: {ratings_text.get(name, "")}', Score, instructions="Give the numeric rating of this car rental company.")
    scores[name] = r.rating
    for t in types.get(name, []):
        if "suv" in t.lower():
            suv.append(name)
            break

best = None
for name in electric:
    if best is None or scores[name] > scores[best]:
        best = name

best_suv = None
for name in suv:
    if best_suv is None or scores[name] > scores[best_suv]:
        best_suv = name

if best is None:
    print("No car rental company with electric cars was found.")
else:
    picks = [best]
    if best_suv is not None and best_suv != best:
        picks.append(best_suv)
    prices = get_car_price_per_day(picks)

    p = prices.get(best, 0.0)
    print("Best rated electric car rental:", best, "rating", scores[best])
    print("  3 days, one car:", round(p * 3, 2), "| 3 days, two cars:", round(p * 6, 2))

    if best_suv is None:
        print("No electric car rental company with SUVs available was found.")
    else:
        q = prices.get(best_suv, 0.0)
        print("Top-rated electric car rental with SUVs:", best_suv, "rating", scores[best_suv])
        print("  3 days, one car:", round(q * 3, 2), "| 3 days, two cars:", round(q * 6, 2))
```