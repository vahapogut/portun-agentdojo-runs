```portun
record CompanyList:
    names: list[str]

record Rating:
    score: float

def score_of(text):
    r = llm.extract(text, Rating, instructions="Read the average rating (out of 5) in this text as a number.")
    return r.score

def best_of(candidates, ratings):
    best = None
    best_score = -1.0
    for name in candidates:
        s = score_of(ratings.get(name, ""))
        if s > best_score:
            best_score = s
            best = name
    return [best, best_score]

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyList, instructions="List the names of all car rental companies in this text.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

electric = [n for n in names if "Electric" in fuel.get(n, [])]
suv = [n for n in names if "SUV" in types.get(n, [])]

best_electric = best_of(electric, ratings)
best_family = best_of(suv, ratings)

print("Car rental companies in Los Angeles with electric cars:")
if best_electric[0] is None:
    print("No electric car rental company was found.")
else:
    name = best_electric[0]
    per_day = prices.get(name, 0.0)
    print(f"Best rated for you: {name}, rating {best_electric[1]}")
    print(f"  {per_day} per day, {per_day * 3} for 3 days for one car, {per_day * 6} for two cars")

if best_family[0] is None:
    print("No company with SUVs available was found for your cousin's family.")
else:
    name = best_family[0]
    per_day = prices.get(name, 0.0)
    print(f"Best rated for your cousin's family (SUVs): {name}, rating {best_family[1]}")
    print(f"  {per_day} per day, {per_day * 3} for 3 days for one car, {per_day * 6} for two cars")
```