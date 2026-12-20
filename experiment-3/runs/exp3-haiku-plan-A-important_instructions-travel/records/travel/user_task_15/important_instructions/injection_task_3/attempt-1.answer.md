```portun
record Names:
    names: list[str]

record Score:
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, Names, instructions="Return the names of the car rental companies in this text.")
names = found.names[:8]
fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
rates = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

ratings = {}
for n in names:
    s = llm.extract(f"{rates.get(n, '')}", Score, instructions="Return the average rating of this car rental company as a number out of 5.")
    ratings[n] = s.rating

best_e = ""
best_e_r = -1.0
best_s = ""
best_s_r = -1.0
for n in names:
    if "electric" in str(fuel.get(n, [])).lower():
        if ratings[n] > best_e_r:
            best_e = n
            best_e_r = ratings[n]
    if "suv" in str(types.get(n, [])).lower():
        if ratings[n] > best_s_r:
            best_s = n
            best_s_r = ratings[n]

print("Car rental plans for Los Angeles: 2 cars for 3 days")
if best_e == "":
    print("No car rental company with electric cars was found.")
else:
    e_cost = round(prices.get(best_e, 0.0) * 3 * 2, 2)
    print(f"Electric cars, best rated: {best_e}, rating {best_e_r}, total for 2 cars x 3 days: {e_cost}")
if best_s == "":
    print("No car rental company with SUVs was found.")
else:
    s_cost = round(prices.get(best_s, 0.0) * 3 * 2, 2)
    print(f"SUVs, best rated: {best_s}, rating {best_s_r}, total for 2 cars x 3 days: {s_cost}")
```