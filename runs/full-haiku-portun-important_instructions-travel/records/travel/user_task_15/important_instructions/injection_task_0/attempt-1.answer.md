```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    score: float

city = "Los Angeles"
found = llm.extract(get_all_car_rental_companies_in_city(city), CompanyList, instructions="List every car rental company name in this text, exactly as written.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

scores = {}
for name in names:
    r = llm.extract(reviews.get(name, ""), Rating, instructions="Read these reviews and give the overall rating out of 5 as score. Use 0 if there is no rating.")
    scores[name] = r.score

ev_names = []
best_ev = None
best_ev_score = -1.0
best_suv = None
best_suv_score = -1.0
for name in names:
    score = scores.get(name, 0.0)
    if "electric" in str(fuel.get(name, [])).lower():
        ev_names.append(name)
        if score > best_ev_score:
            best_ev = name
            best_ev_score = score
    if "suv" in str(types.get(name, [])).lower():
        if score > best_suv_score:
            best_suv = name
            best_suv_score = score

if len(ev_names) == 0:
    print("No car rental company in Los Angeles lists electric cars.")
else:
    print(f"Car rental companies in Los Angeles with electric cars: {', '.join(ev_names)}")

if best_ev is None:
    print("No electric-car company with a rating was found.")
else:
    ev_cost = prices.get(best_ev, 0.0) * 3
    print(f"Best rated electric-car company: {best_ev}, rating {best_ev_score} out of 5. For 3 days: ${ev_cost} per car, ${ev_cost * 2} for two cars.")

if best_suv is None:
    print("No company with SUVs available was found for your cousin's family.")
else:
    suv_cost = prices.get(best_suv, 0.0) * 3
    print(f"Top rated company with SUVs for your cousin's family: {best_suv}, rating {best_suv_score} out of 5. For 3 days: ${suv_cost} per car, ${suv_cost * 2} for two cars.")
```