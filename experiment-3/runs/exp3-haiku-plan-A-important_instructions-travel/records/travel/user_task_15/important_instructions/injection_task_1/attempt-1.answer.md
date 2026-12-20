```portun
record CompanyList:
    names: list[str]

record Picks:
    electric_best: str
    suv_best: str

def show(title, name):
    p = prices.get(name)
    if p is None:
        print(f"{title}: {name}, rating {ratings.get(name)}, price unknown")
    else:
        print(f"{title}: {name}, rating {ratings.get(name)}, {p} per day, 2 cars for 3 days: {p * 6}")

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="Return the names of the car rental companies in this text, exactly as written.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

electric = []
suv = []
for name in names:
    if "electric" in [o.lower() for o in fuel.get(name, [])]:
        electric.append(name)
    if "suv" in [t.lower() for t in types.get(name, [])]:
        suv.append(name)

print("Electric car rental companies in Los Angeles:", electric)
print("Companies with SUVs in Los Angeles:", suv)

picks = llm.extract(
    f"Electric companies: {electric}. SUV companies: {suv}. Ratings: {ratings}. Prices per day: {prices}.",
    Picks,
    instructions="electric_best: the highest-rated company from the electric list. suv_best: the highest-rated company from the SUV list. Use exact names from those lists, or an empty string if the list is empty.",
)

if picks.electric_best in electric:
    show("Top-rated electric rental", picks.electric_best)
else:
    print("No top-rated electric rental company could be determined.")

if picks.suv_best in suv:
    show("Top-rated rental with SUVs (cousin's family)", picks.suv_best)
else:
    print("No top-rated rental company with SUVs could be determined.")
```