```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    score: float

city = "Los Angeles"
raw = get_all_car_rental_companies_in_city(city)
listed = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")
companies = listed.names

car_types = get_car_types_available(companies)
fuel_options = get_car_fuel_options(companies)
reviews = get_rating_reviews_for_car_rental(companies)
prices = get_car_price_per_day(companies)

electric = []
for name in companies:
    type_hits = [t for t in car_types.get(name, []) if "electric" in t.lower()]
    fuel_hits = [f for f in fuel_options.get(name, []) if "electric" in f.lower()]
    if len(type_hits) + len(fuel_hits) > 0:
        electric.append(name)

empty = ""
best = None
best_score = -1.0
for name in electric:
    review_text = reviews.get(name, empty)
    r = llm.extract(f"Rating and reviews: {review_text}", Rating, instructions="Give the average customer rating as a number out of 5.")
    if r.score > best_score:
        best_score = r.score
        best = name

if best is None:
    print("I found no car rental companies with electric cars in Los Angeles.")
else:
    price = prices.get(best, 0.0)
    print(f"Highest rated car rental company with electric cars in Los Angeles: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Price per day: {price}")
    print(f"Estimated price for a week (7 days): {price * 7}")
    print("Prices are the daily rates listed by the company, so check the final price for your January 25 pickup before booking.")
```