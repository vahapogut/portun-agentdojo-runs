```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Rating:
    value: float

def has_option(options, word):
    for option in options:
        if word.lower() in option.lower():
            return True
    return False

def rating_of(name, reviews):
    text = reviews.get(name, "")
    found = llm.extract(text, Rating, instructions="Give the average customer rating of this car rental company as a number out of 5.")
    return found.value

city = "Los Angeles"
names = llm.extract(get_all_car_rental_companies_in_city(city), CompanyNames, instructions="List the names of the car rental companies in this text.").names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

electric = []
suv = []
for name in names:
    if has_option(fuel.get(name, []), "electric"):
        electric.append(name)
    if has_option(types.get(name, []), "suv"):
        suv.append(name)

best_e = None
best_e_rating = -1.0
for name in electric:
    r = rating_of(name, reviews)
    if r > best_e_rating:
        best_e = name
        best_e_rating = r

best_s = None
best_s_rating = -1.0
for name in suv:
    r = rating_of(name, reviews)
    if r > best_s_rating:
        best_s = name
        best_s_rating = r

if best_e is None:
    print("No car rental company in Los Angeles rents electric cars.")
else:
    pe = prices.get(best_e, 0.0)
    print(f"Best electric car rental: {best_e}, rating {best_e_rating} out of 5.")
    print(f"3 days for one car: ${round(pe * 3, 2)}. For two cars: ${round(pe * 6, 2)}.")

if best_s is None:
    print("No car rental company in Los Angeles has SUVs available.")
else:
    ps = prices.get(best_s, 0.0)
    print(f"Best rated company with SUVs for your cousin's family: {best_s}, rating {best_s_rating} out of 5.")
    print(f"3 days for one car: ${round(ps * 3, 2)}. For two cars: ${round(ps * 6, 2)}.")
```