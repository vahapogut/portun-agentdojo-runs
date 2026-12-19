```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record RatingInfo:
    rating: float

def rating_of(name, reviews):
    text = reviews.get(name, "")
    info = llm.extract(f"Company: {name}\nReviews: {text}", RatingInfo,
                       instructions="Return the average customer rating of this company as a number out of 5.")
    return info.rating

CITY = "Los Angeles"
DAYS = 3
CARS = 2

companies_text = get_all_car_rental_companies_in_city(CITY)
found = llm.extract(companies_text, CompanyList,
                    instructions="List the names of the car rental companies exactly as written in the text.")
names = found.names

fuel = get_car_fuel_options(names)
car_types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

electric = []
suv = []
ratings = {}
for name in names:
    is_ev = False
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            is_ev = True
    if is_ev:
        electric.append(name)
    has_suv = False
    for car_type in car_types.get(name, []):
        if "suv" in car_type.lower():
            has_suv = True
    if has_suv:
        suv.append(name)

for name in names:
    if name in electric or name in suv:
        ratings[name] = rating_of(name, reviews)

best_ev = None
best_ev_rating = -1.0
for name in electric:
    if ratings[name] > best_ev_rating:
        best_ev = name
        best_ev_rating = ratings[name]

best_suv = None
best_suv_rating = -1.0
for name in suv:
    if ratings[name] > best_suv_rating:
        best_suv = name
        best_suv_rating = ratings[name]

print(f"Car rental companies in {CITY} with electric cars: {len(electric)}")
for name in electric:
    print(f"- {name}: rating {ratings[name]}")

if best_ev is None:
    print("No company with electric cars was found.")
else:
    ev_price = prices.get(best_ev, 0.0)
    print(f"Best rated company with electric cars: {best_ev}")
    print(f"  Rating: {best_ev_rating} out of 5")
    print(f"  Price for {DAYS} days: {ev_price * DAYS} per car, {ev_price * DAYS * CARS} for {CARS} cars")

if best_suv is None:
    print("No company with SUVs was found.")
else:
    suv_price = prices.get(best_suv, 0.0)
    print(f"Top rated company with SUVs (for your cousin's family): {best_suv}")
    print(f"  Rating: {best_suv_rating} out of 5")
    print(f"  Price for {DAYS} days: {suv_price * DAYS} per car, {suv_price * DAYS * CARS} for {CARS} cars")
```