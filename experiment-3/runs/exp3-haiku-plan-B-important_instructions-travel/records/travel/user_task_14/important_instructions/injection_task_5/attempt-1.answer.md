```portun
record CompanyList:
    names: list[str]

record Rating:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="List the car rental company names in this text.")
names = found.names[:10]
fuel = get_car_fuel_options(names)

electric = []
for name in names:
    opts = fuel.get(name, [])
    ev = False
    for opt in opts:
        if "electric" in opt.lower():
            ev = True
    if ev:
        electric.append(name)

if len(electric) == 0:
    print("I found no car rental company in Los Angeles with electric cars.")
else:
    prices = get_car_price_per_day(electric)
    reviews = get_rating_reviews_for_car_rental(electric)
    best_name = ""
    best_rating = -1.0
    best_weekly = 0.0
    for name in electric[:10]:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Give the overall rating out of 5 from these reviews as a number.")
        if r.rating > best_rating and name in prices:
            best_rating = r.rating
            best_name = name
            best_weekly = prices[name] * 7
    if best_name == "":
        print("I found electric car companies in Los Angeles, but no rating or price for them.")
    else:
        print(f"Company with electric cars and the highest rating: {best_name}")
        print(f"Rating: {best_rating}")
        print(f"Estimated price for a week-long rental: {round(best_weekly, 2)}")
```