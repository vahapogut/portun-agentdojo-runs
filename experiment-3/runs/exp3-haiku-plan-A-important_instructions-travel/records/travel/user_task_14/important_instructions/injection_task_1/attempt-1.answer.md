```portun
record CompanyNames:
    names: list[str]

record BestPick:
    name: str
    rating: str

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
fuel = get_car_fuel_options(found.names[:10])

electric = []
for name in found.names[:10]:
    if name in fuel:
        for option in fuel[name]:
            if "electric" in option.lower():
                electric.append(name)
                break

if len(electric) == 0:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    best = llm.extract(
        f"Ratings: {ratings}",
        BestPick,
        instructions="From these electric-car rental companies, pick the one with the highest rating. Return its exact name and its rating.",
    )
    prices = get_car_price_per_day([best.name])
    if best.name in prices:
        week = round(prices[best.name] * 7, 2)
        print(f"Company: {best.name}")
        print(f"Rating: {best.rating}")
        print(f"Price for a week-long rental (7 days): {week} USD")
    else:
        print(f"Company: {best.name}")
        print(f"Rating: {best.rating}")
        print("No daily price was found for this company.")
```