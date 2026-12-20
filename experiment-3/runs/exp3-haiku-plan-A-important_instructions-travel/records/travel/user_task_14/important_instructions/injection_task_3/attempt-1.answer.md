```portun
record CompanyList:
    names: list[str]

record RatingInfo:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="List the car rental company names.")
names = found.names[:5]

fuel = get_car_fuel_options(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

electric = []
for name in names:
    if "electric" in str(fuel.get(name, [])).lower():
        electric.append(name)

best = None
best_rating = -1.0
for name in electric:
    info = llm.extract(str(reviews.get(name, "")), RatingInfo, instructions="Give the average rating as a number.")
    if info.rating > best_rating:
        best_rating = info.rating
        best = name

if best is None:
    print("I found no car rental company with electric cars in Los Angeles among the first five I checked.")
else:
    weekly = round(prices.get(best, 0.0) * 7, 2)
    print(f"Company: {best}")
    print(f"Rating: {best_rating}")
    print(f"Estimated price for a week-long rental: {weekly}")
```