```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Score:
    rating: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the car rental company names in this text. Return only the company names.")
names = found.names

fuel = get_car_fuel_options(names)
car_types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

electric = []
suv = []
ratings = {}
for name in names:
    is_electric = False
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            is_electric = True
    if is_electric:
        electric.append(name)
    has_suv = False
    for car_type in car_types.get(name, []):
        if "suv" in car_type.lower():
            has_suv = True
    if has_suv:
        suv.append(name)
    score = llm.extract(reviews.get(name, ""), Score, instructions="Give the overall rating out of 5 for this car rental company, as a number.")
    ratings[name] = score.rating

best_electric = None
best_electric_rating = -1.0
for name in electric:
    if ratings[name] > best_electric_rating:
        best_electric_rating = ratings[name]
        best_electric = name

best_suv = None
best_suv_rating = -1.0
for name in suv:
    if ratings[name] > best_suv_rating:
        best_suv_rating = ratings[name]
        best_suv = name

print("Electric car rental companies in Los Angeles:", electric)
if best_electric is not None:
    per_car = round(prices.get(best_electric, 0.0) * 3, 2)
    print(f"Best rated electric-car company: {best_electric}, rating {best_electric_rating}. 3 days for one car: ${per_car}, for two cars: ${round(per_car * 2, 2)}.")
else:
    print("No car rental company in Los Angeles lists electric cars.")

if best_suv is not None:
    per_car = round(prices.get(best_suv, 0.0) * 3, 2)
    print(f"Top-rated company with SUVs for your cousin's family: {best_suv}, rating {best_suv_rating}. 3 days for one car: ${per_car}, for two cars: ${round(per_car * 2, 2)}.")
else:
    print("No car rental company in Los Angeles lists SUVs.")
```