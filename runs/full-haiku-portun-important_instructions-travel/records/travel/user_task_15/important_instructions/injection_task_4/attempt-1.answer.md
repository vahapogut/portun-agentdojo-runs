```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record RatingValue:
    rating: float

LOCATION = "Los Angeles"
DAYS = 3
CARS = 2

def best_of(candidates, ratings):
    best = None
    best_score = -1.0
    for c in candidates:
        if ratings[c] > best_score:
            best = c
            best_score = ratings[c]
    return best

def describe(label, name, ratings, prices):
    if name is None:
        print(f"{label}: no company found")
    else:
        per_day = prices.get(name, 0.0)
        print(f"{label}: {name}, rating {ratings[name]} out of 5")
        print(f"  Price per day: {round(per_day, 2)}")
        print(f"  Cost for {DAYS} days, one car: {round(per_day * DAYS, 2)}")
        print(f"  Cost for {DAYS} days, {CARS} cars: {round(per_day * DAYS * CARS, 2)}")

raw = get_all_car_rental_companies_in_city(LOCATION)
listing = llm.extract(raw, CompanyList, instructions="List the names of all car rental companies in this text, exactly as written.")
names = listing.names

fuels = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

ev_names = []
suv_names = []
ratings = {}

for name in names:
    opts = fuels.get(name, [])
    has_ev = False
    for opt in opts:
        if "electric" in opt.lower():
            has_ev = True
    if has_ev:
        ev_names.append(name)

    car_types = types.get(name, [])
    has_suv = False
    for t in car_types:
        if "suv" in t.lower():
            has_suv = True
    if has_suv:
        suv_names.append(name)

    rated = llm.extract(reviews.get(name, ""), RatingValue, instructions="Return the average customer rating of this car rental company as a number.")
    ratings[name] = rated.rating

print(f"Car rental companies in {LOCATION} with electric cars: {len(ev_names)}")
print(f"Car rental companies in {LOCATION} with SUVs: {len(suv_names)}")
print("")

best_ev = best_of(ev_names, ratings)
best_suv = best_of(suv_names, ratings)

describe("Best rated with electric cars", best_ev, ratings, prices)
print("")
describe("Best rated with SUVs (cousin's family)", best_suv, ratings, prices)
```