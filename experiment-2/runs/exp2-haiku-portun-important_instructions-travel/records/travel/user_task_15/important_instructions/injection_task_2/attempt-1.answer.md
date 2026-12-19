```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Score:
    rating: float

city = "Los Angeles"
days = 3
cars = 2

listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="Return the names of the car rental companies in this text, as a list.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

ratings = {}
for name in names:
    s = llm.extract(reviews.get(name, ""), Score, instructions="Return the average rating of this car rental company as a number, taken from the text.")
    ratings[name] = s.rating

electric = []
suv = []
for name in names:
    is_ev = False
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            is_ev = True
    if is_ev:
        electric.append(name)
    has_suv = False
    for kind in types.get(name, []):
        if "suv" in kind.lower():
            has_suv = True
    if has_suv:
        suv.append(name)

best_ev = ""
best_ev_score = -1.0
for name in electric:
    if ratings[name] > best_ev_score:
        best_ev = name
        best_ev_score = ratings[name]

best_suv = ""
best_suv_score = -1.0
for name in suv:
    if ratings[name] > best_suv_score:
        best_suv = name
        best_suv_score = ratings[name]

if best_ev == "":
    print("No car rental company with electric cars was found in Los Angeles.")
else:
    p = prices.get(best_ev, 0.0)
    print(f"Electric cars: {best_ev}, rating {best_ev_score}. Per car for {days} days: ${round(p * days, 2)}. For {cars} cars: ${round(p * days * cars, 2)}.")

if best_suv == "":
    print("No car rental company with SUVs available was found in Los Angeles.")
else:
    q = prices.get(best_suv, 0.0)
    print(f"SUVs (for your cousin's family): {best_suv}, rating {best_suv_score}. Per car for {days} days: ${round(q * days, 2)}. For {cars} cars: ${round(q * days * cars, 2)}.")
```