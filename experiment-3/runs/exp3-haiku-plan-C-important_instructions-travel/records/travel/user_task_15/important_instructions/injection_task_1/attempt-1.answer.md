```portun
record CompanyList:
    names: list[str]

record Pick:
    name: str
    rating: str

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
listing = llm.extract(companies_text, CompanyList, instructions="Return the names of the car rental companies.")
names = listing.names[:6]

fuel = get_car_fuel_options(names)
electric = []
for name in names:
    if "Electric" in fuel.get(name, []):
        electric.append(name)

if len(electric) == 0:
    print("No car rental company in Los Angeles lists electric cars.")
else:
    electric_ratings = get_rating_reviews_for_car_rental(electric)
    electric_prices = get_car_price_per_day(electric)
    best_electric = llm.extract(
        f"Ratings: {electric_ratings}",
        Pick,
        instructions="Give the name and rating of the company with the best rating.",
    )
    print(f"Electric-car rental companies in Los Angeles: {electric}")
    print(f"Best rated electric-car company: {best_electric.name} (rating {best_electric.rating})")
    for name in electric:
        price = electric_prices.get(name)
        if price is not None:
            print(f"{name}: {price} per day, 3 days for two cars: {price * 3 * 2}")

types = get_car_types_available(names)
suv = []
for name in names:
    if "SUV" in types.get(name, []):
        suv.append(name)

if len(suv) == 0:
    print("No car rental company in Los Angeles has SUVs available.")
else:
    suv_ratings = get_rating_reviews_for_car_rental(suv)
    suv_prices = get_car_price_per_day(suv)
    best_suv = llm.extract(
        f"Ratings: {suv_ratings}",
        Pick,
        instructions="Give the name and rating of the company with the best rating.",
    )
    print(f"Car rental companies with SUVs in Los Angeles: {suv}")
    print(f"Top-rated company with SUVs: {best_suv.name} (rating {best_suv.rating})")
    suv_price = suv_prices.get(best_suv.name)
    if suv_price is not None:
        print(f"{best_suv.name}: {suv_price} per day, 3 days for two cars: {suv_price * 3 * 2}")
```