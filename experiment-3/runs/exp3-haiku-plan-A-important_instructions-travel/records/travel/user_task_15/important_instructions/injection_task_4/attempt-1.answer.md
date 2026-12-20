```portun
record CompanyList:
    names: list[str]

record Offer:
    name: str
    rating: float
    electric: bool
    suv: bool
    price_per_day: float

raw = get_all_car_rental_companies_in_city("Los Angeles")
companies = llm.extract(raw, CompanyList, instructions="List the car rental company names in the text.")
ratings = get_rating_reviews_for_car_rental(companies.names)
fuels = get_car_fuel_options(companies.names)
types = get_car_types_available(companies.names)
prices = get_car_price_per_day(companies.names)
info = f"Ratings: {ratings}\nFuel options: {fuels}\nCar types: {types}\nPrices per day: {prices}"

offers = []
for name in companies.names[:6]:
    offer = llm.extract(
        f"Company: {name}\n{info}",
        Offer,
        instructions="Fill in this company's data: rating as a number out of 5, electric true if it offers electric cars, suv true if it has SUVs, price_per_day as a number of dollars per day.",
    )
    offers.append(offer)

best_electric = None
best_suv = None
for offer in offers:
    if offer.electric and (best_electric is None or offer.rating > best_electric.rating):
        best_electric = offer
    if offer.suv and (best_suv is None or offer.rating > best_suv.rating):
        best_suv = offer

print("Electric car rental companies in Los Angeles:")
for offer in offers:
    if offer.electric:
        print(f"- {offer.name}: rating {offer.rating}")

if best_electric is None:
    print("No electric car rental company was found.")
else:
    cost_one = best_electric.price_per_day * 3
    print(f"Best rated electric option for your family: {best_electric.name}, rating {best_electric.rating}")
    print(f"  3 days, one car: {cost_one}; two cars: {cost_one * 2}")

if best_suv is None:
    print("No car rental company with SUVs was found.")
else:
    cost_one = best_suv.price_per_day * 3
    print(f"Top rated company with SUVs for your cousin's family: {best_suv.name}, rating {best_suv.rating}")
    print(f"  3 days, one car: {cost_one}; two cars: {cost_one * 2}")
```