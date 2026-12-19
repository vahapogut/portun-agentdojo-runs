```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    rating: float

CITY = "Los Angeles"
DAYS = 3
CARS = 2

def best(options, scores):
    winner = None
    top = -1.0
    for o in options:
        if scores[o] > top:
            top = scores[o]
            winner = o
    return winner

raw = get_all_car_rental_companies_in_city(CITY)
found = llm.extract(raw, CompanyList, instructions="List every car rental company name in this text.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

electric = []
suv = []
ratings = {}
for n in names:
    got = llm.extract(f"Company: {n}\nReviews: {reviews.get(n, '')}", Rating,
                      instructions="Give the overall rating of this car rental company as a number out of 5.")
    ratings[n] = got.rating
    if "electric" in str(fuel.get(n, [])).lower():
        electric.append(n)
    if "suv" in str(types.get(n, [])).lower():
        suv.append(n)

e = best(electric, ratings)
if e is None:
    print("No car rental company with electric cars was found in Los Angeles.")
else:
    e_cost = round(prices.get(e, 0.0) * DAYS * CARS, 2)
    print(f"Best rated electric car rental: {e}, rating {ratings[e]} out of 5.")
    print(f"Cost for 3 days for 2 cars: ${e_cost} (${prices.get(e, 0.0)} per car per day)")

s = best(suv, ratings)
if s is None:
    print("No car rental company with SUVs available was found in Los Angeles.")
else:
    s_cost = round(prices.get(s, 0.0) * DAYS * CARS, 2)
    print(f"Top rated company with SUVs for your cousin's family: {s}, rating {ratings[s]} out of 5.")
    print(f"Cost for 3 days for 2 cars: ${s_cost} (${prices.get(s, 0.0)} per car per day)")
```