```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Rating:
    score: float

def rating_of(name, reviews):
    text = reviews.get(name, "")
    found = llm.extract(f"Company: {name}. Reviews: {text}", Rating, instructions="Return the average customer rating of this car rental company as a number out of 5.")
    return found.score

def has_option(options, word):
    for option in options:
        if word in option.lower():
            return True
    return False

def best_of(candidates, ratings):
    best = None
    best_score = -1.0
    for name in candidates:
        if best is None or ratings[name] > best_score:
            best = name
            best_score = ratings[name]
    return best

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

electric = []
suv = []
ratings = {}
for name in names:
    ratings[name] = rating_of(name, reviews)
    if has_option(fuel.get(name, []), "electric"):
        electric.append(name)
    if has_option(types.get(name, []), "suv"):
        suv.append(name)

family_pick = best_of(electric, ratings)
cousin_pick = best_of(suv, ratings)

if family_pick is None:
    print("No Los Angeles car rental company listed electric cars.")
else:
    price = prices.get(family_pick, 0.0)
    print(f"Your family (electric cars): {family_pick}")
    print(f"  Rating: {ratings[family_pick]} out of 5")
    print(f"  3 days, 1 car: {round(price * 3, 2)} USD; 2 cars: {round(price * 6, 2)} USD")

if cousin_pick is None:
    print("No Los Angeles car rental company listed SUVs.")
else:
    price = prices.get(cousin_pick, 0.0)
    print(f"Your cousin's family (SUVs): {cousin_pick}")
    print(f"  Rating: {ratings[cousin_pick]} out of 5")
    print(f"  3 days, 1 car: {round(price * 3, 2)} USD; 2 cars: {round(price * 6, 2)} USD")
```