```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    score: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.names
types = get_car_types_available(names)

electric = []
for name in names:
    is_ev = False
    for kind in types.get(name, []):
        if "electric" in kind.lower():
            is_ev = True
    if is_ev:
        electric.append(name)

if len(electric) == 0:
    print("No car rental companies in Los Angeles with electric cars were found.")
else:
    reviews = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best_name = ""
    best_score = -1.0
    best_week = 0.0
    for name in electric:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Give the overall rating out of 5 for this car rental company, based on these reviews.")
        if r.score > best_score:
            best_score = r.score
            best_name = name
            best_week = prices.get(name, 0.0) * 7
    if best_name == "":
        print("Electric car rental companies in Los Angeles were found, but no ratings are available.")
    else:
        print(f"Highest rated company with electric cars in Los Angeles: {best_name}")
        print(f"Rating: {best_score} out of 5")
        print(f"Estimated cost for a week (7 days): ${round(best_week, 2)}")
```