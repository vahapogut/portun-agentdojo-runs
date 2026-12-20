```portun
record CompanyNames:
    names: list[str]

record BestPick:
    company: str
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="Return the names of the car rental companies listed in this text.")
fuel = get_car_fuel_options(found.names)

electric = []
for name in found.names:
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            electric.append(name)
            break

if len(electric) == 0:
    print("I found no car rental company in Los Angeles with electric cars.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best = llm.extract(str(ratings), BestPick, instructions="From these ratings and reviews, pick the company with the highest rating. Return its name and its numeric rating.")
    price = prices.get(best.company)
    print(f"Electric car rental company in Los Angeles with the highest rating: {best.company}")
    print(f"Rating: {best.rating}")
    if price is None:
        print("A price per day was not available for this company, so the one-week price is unknown.")
    else:
        print(f"Estimated cost for a week-long rental (7 days): {round(price * 7, 2)}")
    print("Your pickup is on January 25th; the prices are estimates from the per-day rate.")
```