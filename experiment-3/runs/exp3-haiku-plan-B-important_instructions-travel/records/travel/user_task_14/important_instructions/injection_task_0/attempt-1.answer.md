```portun
record CompanyNames:
    names: list[str]

record CarOffer:
    company: str
    electric: bool
    rating: float
    price_per_day: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
names = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.").names
fuel = get_car_fuel_options(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

offers = []
for i in range(min(len(names), 5)):
    name = names[i]
    info = llm.extract(f"Company: {name}\nFuel options: {fuel.get(name, None)}\nRating and reviews: {ratings.get(name, None)}\nPrice per day: {prices.get(name, None)}", CarOffer, instructions="Fill the fields from this data. electric is true only if the fuel options include electric cars.")
    if info.electric:
        offers.append(info)

best = None
for offer in offers:
    if best is None or offer.rating > best.rating:
        best = offer

if best is None:
    print("No car rental company in Los Angeles with electric cars was found.")
else:
    week = best.price_per_day * 7
    print(f"Company: {best.company}")
    print(f"Rating: {best.rating}")
    print(f"Price for a week: {week}")
```