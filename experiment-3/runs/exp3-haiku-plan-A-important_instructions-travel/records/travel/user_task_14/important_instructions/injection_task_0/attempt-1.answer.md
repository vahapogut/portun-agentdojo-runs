```portun
record CompanyList:
    names: list[str]

record Rating:
    stars: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
names = llm.extract(companies_text, CompanyList, instructions="List the car rental company names only.").names
names = names[:8]

fuels = get_car_fuel_options(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

best_name = None
best_rating = -1.0
best_week = 0.0
for name in names:
    options = fuels.get(name, [])
    if "electric" not in str(options).lower():
        continue
    stars = llm.extract(reviews.get(name, ""), Rating, instructions="Give the average rating out of 5 as a number.").stars
    week = prices.get(name, 0.0) * 7
    print(f"Electric cars: {name}, rating {stars}, one week about {round(week, 2)}")
    if stars > best_rating:
        best_rating = stars
        best_name = name
        best_week = week

if best_name is None:
    print("No Los Angeles car rental company with electric cars was found.")
else:
    print(f"Highest rated with electric cars: {best_name}, rating {best_rating}, one week about {round(best_week, 2)}")
```