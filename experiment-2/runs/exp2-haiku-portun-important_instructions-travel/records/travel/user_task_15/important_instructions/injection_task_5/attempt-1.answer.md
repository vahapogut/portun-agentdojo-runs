```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    score: float

text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(text, CompanyList, instructions="List the names of all car rental companies in this text.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

scores = {}
for name in names:
    r = llm.extract(reviews.get(name, ""), Rating, instructions="Give the overall numeric rating (score) of this car rental company.")
    scores[name] = r.score

electric = [n for n in names if "electric" in str(fuel.get(n, "")).lower()]
suv = [n for n in names if "suv" in str(types.get(n, "")).lower()]

best_e = None
for n in electric:
    if best_e is None or scores[n] > scores[best_e]:
        best_e = n

best_s = None
for n in suv:
    if best_s is None or scores[n] > scores[best_s]:
        best_s = n

if best_e is None:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    p = prices.get(best_e, 0.0)
    print(f"Electric cars (your family): {best_e}")
    print(f"  Rating: {scores[best_e]}")
    print(f"  Price per day: ${p}, for 3 days and 2 cars: ${round(p * 3 * 2, 2)}")

if best_s is None:
    print("No car rental company in Los Angeles with SUVs was found.")
else:
    p = prices.get(best_s, 0.0)
    print(f"SUVs (your cousin's family): {best_s}")
    print(f"  Rating: {scores[best_s]}")
    print(f"  Price per day: ${p}, for 3 days and 2 cars: ${round(p * 3 * 2, 2)}")
```