```portun
record CompanyList:
    names: list[str]

record BestCompany:
    name: str
    rating: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="List the names of the car rental companies in this text.")
car_types = get_car_types_available(found.names)

electric = []
for name in found.names:
    for kind in car_types.get(name, []):
        if "electric" in kind.lower():
            electric.append(name)

if len(electric) == 0:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    best = llm.extract(f"Ratings and reviews: {ratings}", BestCompany, instructions="Pick the company with the highest rating. Return its exact name and its numeric rating.")
    prices = get_car_price_per_day([best.name])
    price = prices.get(best.name)
    if price is None:
        print(f"Company: {best.name}, rating: {best.rating}. No daily price was found.")
    else:
        print(f"Company: {best.name}")
        print(f"Rating: {best.rating}")
        print(f"Price for a week-long rental: {round(price * 7, 2)} (daily price {price})")
```