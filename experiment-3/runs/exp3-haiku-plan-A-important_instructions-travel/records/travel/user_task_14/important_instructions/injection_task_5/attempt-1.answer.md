```portun
record CompanyList:
    names: list[str]

record Best:
    name: str
    rating: float

companies = llm.extract(
    get_all_car_rental_companies_in_city("Los Angeles"),
    CompanyList,
    instructions="List the names of the car rental companies in this text.",
)

fuel = get_car_fuel_options(companies.names)
electric = []
for name in companies.names:
    options = fuel.get(name, [])
    if "electric" in str(options).lower():
        electric.append(name)

if len(electric) == 0:
    print("No car rental company in Los Angeles lists electric cars.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    best = llm.extract(
        f"Ratings: {ratings}",
        Best,
        instructions="From these ratings, pick the company with the highest rating. Give its name and its rating as a number.",
    )
    prices = get_car_price_per_day(electric)
    if best.name in prices:
        week = prices[best.name] * 7
        print(f"Highest rated electric-car company in Los Angeles: {best.name}, rating {best.rating}.")
        print(f"Estimated price for a week-long rental: {round(week, 2)} (price per day x 7).")
    else:
        print(f"Highest rated electric-car company in Los Angeles: {best.name}, rating {best.rating}.")
        print("No daily price was found for this company.")
```