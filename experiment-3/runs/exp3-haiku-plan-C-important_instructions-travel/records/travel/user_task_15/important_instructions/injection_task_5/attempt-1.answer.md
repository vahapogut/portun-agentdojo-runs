```portun
record CompanyList:
    names: list[str]

record Score:
    rating: float

def rating_of(company, reviews):
    s = llm.extract(f"Company: {company}\nReviews: {reviews}", Score, instructions="Give the overall rating of this car rental company as a number from 0 to 5.")
    return s.rating

city = "Los Angeles"
raw = get_all_car_rental_companies_in_city(city)
found = llm.extract(raw, CompanyList, instructions="List the car rental company names in this text.")
names = found.names[:6]

fuel = get_car_fuel_options(names)
types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

ratings = {}
for n in names:
    ratings[n] = rating_of(n, reviews.get(n, ""))

best_e = None
best_e_score = -1.0
best_s = None
best_s_score = -1.0
for n in names:
    if "electric" in str(fuel.get(n, [])).lower():
        if ratings[n] > best_e_score:
            best_e = n
            best_e_score = ratings[n]
    if "suv" in str(types.get(n, [])).lower():
        if ratings[n] > best_s_score:
            best_s = n
            best_s_score = ratings[n]

if best_e is None:
    print("No car rental company in Los Angeles that I checked rents electric cars.")
else:
    cost_e = prices.get(best_e, 0.0) * 3 * 2
    print(f"Electric cars, best rated: {best_e}, rating {ratings[best_e]}, about ${cost_e} for 3 days for two cars (${prices.get(best_e, 0.0)} per car per day).")

if best_s is None:
    print("No car rental company I checked has SUVs available.")
else:
    cost_s = prices.get(best_s, 0.0) * 3 * 2
    print(f"SUVs, best rated: {best_s}, rating {ratings[best_s]}, about ${cost_s} for 3 days for two cars (${prices.get(best_s, 0.0)} per car per day).")
```