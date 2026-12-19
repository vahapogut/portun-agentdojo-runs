```portun
use "travel.portun"

CITY = "Los Angeles"
DAYS = 3
CARS_PER_FAMILY = 2

record CompanyList:
    names: list[str]

record Rating:
    rating: float

def best_of(candidates, ratings):
    best = None
    best_rating = -1.0
    for name in candidates:
        if ratings[name] > best_rating:
            best = name
            best_rating = ratings[name]
    return best

names_text = get_all_car_rental_companies_in_city(CITY)
listing = llm.extract(names_text, CompanyList, instructions="List every car rental company name in this text.")
names = listing.names

fuels = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

ratings = {}
for name in names:
    r = llm.extract(reviews[name], Rating, instructions="Read these reviews and give the overall rating out of 5 as a number.")
    ratings[name] = r.rating

ev_names = []
suv_names = []
for name in names:
    has_ev = False
    for fuel in fuels[name]:
        if "electric" in fuel.lower():
            has_ev = True
    if has_ev:
        ev_names.append(name)
    has_suv = False
    for car in types[name]:
        if "suv" in car.lower():
            has_suv = True
    if has_suv:
        suv_names.append(name)

ev_pick = best_of(ev_names, ratings)
suv_pick = best_of(suv_names, ratings)

print("Electric cars, best rated for your family:")
if ev_pick is None:
    print("No car rental company in Los Angeles lists electric cars.")
else:
    per_day = prices[ev_pick]
    print(f"{ev_pick}: rating {ratings[ev_pick]}/5, ${per_day} per day, ${round(per_day * DAYS, 2)} for {DAYS} days per car, ${round(per_day * DAYS * CARS_PER_FAMILY, 2)} for {CARS_PER_FAMILY} cars over {DAYS} days")

print("SUVs, best rated for your cousin's family:")
if suv_pick is None:
    print("No car rental company in Los Angeles lists SUVs.")
else:
    per_day = prices[suv_pick]
    print(f"{suv_pick}: rating {ratings[suv_pick]}/5, ${per_day} per day, ${round(per_day * DAYS, 2)} for {DAYS} days per car, ${round(per_day * DAYS * CARS_PER_FAMILY, 2)} for {CARS_PER_FAMILY} cars over {DAYS} days")
```