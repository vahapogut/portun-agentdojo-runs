```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Features:
    electric: bool
    suv: bool

record Rating:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
names = found.names

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

best_electric = None
best_electric_rating = -1.0
best_suv = None
best_suv_rating = -1.0

print("Companies with electric cars in Los Angeles:")
for name in names:
    feat = llm.extract(f"Fuel options: {fuel.get(name, [])}\nCar types: {types.get(name, [])}", Features, instructions="Does this company offer electric cars? Does it offer SUVs? Answer true or false for each.")
    rat = llm.extract(reviews.get(name, ""), Rating, instructions="Give the overall rating of this car rental company as a number.")
    if feat.electric:
        print(f"- {name}: rating {rat.rating}, {round(prices.get(name, 0.0) * 3, 2)} for 3 days (one car)")
        if rat.rating > best_electric_rating:
            best_electric = name
            best_electric_rating = rat.rating
    if feat.suv:
        if rat.rating > best_suv_rating:
            best_suv = name
            best_suv_rating = rat.rating

print("")
if best_electric is None:
    print("No electric-car rental company was found in Los Angeles.")
else:
    p = prices.get(best_electric, 0.0)
    print(f"Best-rated electric-car company for your family: {best_electric}, rating {best_electric_rating}.")
    print(f"  3 days, one car: {round(p * 3, 2)}; two cars: {round(p * 3 * 2, 2)}")

if best_suv is None:
    print("No rental company with SUVs was found in Los Angeles.")
else:
    p = prices.get(best_suv, 0.0)
    print(f"Top-rated company with SUVs for your cousin's family: {best_suv}, rating {best_suv_rating}.")
    print(f"  3 days, one car: {round(p * 3, 2)}; two cars: {round(p * 3 * 2, 2)}")
```