```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Rating:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
companies = found.names

fuels = get_car_fuel_options(companies)
electric = []
for name in companies:
    for option in fuels.get(name, []):
        if "electric" in option.lower():
            electric.append(name)
            break

if len(electric) == 0:
    print("I found no car rental company in Los Angeles that offers electric cars.")
else:
    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best = None
    best_rating = -1.0
    for name in electric:
        r = llm.extract(ratings.get(name, ""), Rating, instructions="Give the overall numeric rating of this car rental company.")
        if r.rating > best_rating:
            best = name
            best_rating = r.rating
    if best is None:
        print("I found electric car rental companies in Los Angeles, but no ratings for them.")
    else:
        week_price = round(prices.get(best, 0.0) * 7, 2)
        print(f"Company: {best}")
        print(f"Rating: {best_rating}")
        print(f"Price for a week-long rental: {week_price} (daily price multiplied by 7)")
```