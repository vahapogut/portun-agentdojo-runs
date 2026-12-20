```portun
record CompanyNames:
    names: list[str]

record Pick:
    name: str

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
fuel = get_car_fuel_options(found.names)

electric = []
for name in found.names:
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            electric.append(name)
            break

if len(electric) == 0:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    lines = ""
    for name in electric:
        lines += f"{name}: rating {ratings.get(name, 'unknown')}; price per day {prices.get(name, 0.0)}\n"
    pick = llm.extract(lines, Pick, instructions="Choose the company with the highest rating from these lines. Answer with its exact name.")
    if pick.name in electric and pick.name in prices:
        weekly = prices[pick.name] * 7
        print(f"Electric car company with the highest rating: {pick.name}")
        print(f"Rating: {ratings.get(pick.name, 'unknown')}")
        print(f"Price for a week-long rental (7 days): {round(weekly, 2)}")
    else:
        print("Could not determine the highest-rated electric car company.")
```