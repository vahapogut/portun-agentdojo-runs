```portun
record CarCompanies:
    names: list[str]

record Pick:
    name: str
    rating: str

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CarCompanies, instructions="List the names of the car rental companies in this text.")
fuel = get_car_fuel_options(found.names)

ev = []
for name in found.names:
    if "electric" in str(fuel.get(name, "")).lower():
        ev.append(name)

if len(ev) == 0:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    ratings = get_rating_reviews_for_car_rental(ev)
    prices = get_car_price_per_day(ev)
    pick = llm.extract(
        f"Companies: {ev}\nRatings and reviews: {ratings}",
        Pick,
        instructions="Choose the company with the highest rating among these. Give its name and its rating as written.",
    )
    price = prices.get(pick.name)
    print(f"Company with electric cars and the highest rating: {pick.name}")
    print(f"Rating: {pick.rating}")
    if price is None:
        print("A week-long price was not found for this company.")
    else:
        print(f"Estimated cost for a week (7 days at the daily price): {round(price * 7, 2)}")
```