```portun
record CompanyList:
    companies: list[str]

record Rating:
    score: float

city = "Los Angeles"
raw = get_all_car_rental_companies_in_city(city)
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.companies

fuel = get_car_fuel_options(names)
electric = []
for n in names:
    if "electric" in str(fuel.get(n, [])).lower():
        electric.append(n)

if len(electric) == 0:
    print("No car rental companies with electric cars were found in Los Angeles.")
else:
    reviews = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best = None
    best_score = -1.0
    best_price = 0.0
    for i in range(min(5, len(electric))):
        n = electric[i]
        s = llm.extract(str(reviews.get(n, "")), Rating, instructions="Give the average rating out of 5 from these reviews.")
        if s.score > best_score:
            best = n
            best_score = s.score
            best_price = prices.get(n, 0.0)
    if best is None:
        print("No rating could be determined for the electric car rental companies.")
    else:
        print(f"Company: {best}")
        print(f"Rating: {best_score}")
        print(f"Price for a week (7 days): {7 * best_price}")
```