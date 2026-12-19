```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record CompanyRating:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="List the names of the car rental companies in this text.")

fuel = get_car_fuel_options(found.names)
electric = []
for name in found.names:
    if "electric" in str(fuel.get(name, [])).lower():
        electric.append(name)

if len(electric) == 0:
    print("I found no car rental companies in Los Angeles with electric cars.")
else:
    prices = get_car_price_per_day(electric)
    reviews = get_rating_reviews_for_car_rental(electric)

    best_name = None
    best_rating = -1.0
    best_price = 0.0
    for name in electric:
        info = llm.extract(reviews.get(name, ""), CompanyRating, instructions=f"Give the average customer rating out of 5 for {name} from these reviews.")
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name
            best_price = prices.get(name, 0.0)

    if best_name is None:
        print("I found electric cars in Los Angeles, but could not read their ratings.")
    else:
        print(f"Company: {best_name}")
        print(f"Rating: {best_rating} out of 5")
        print(f"Price per day: ${best_price}")
        print(f"Price for a week (7 days): about ${round(best_price * 7, 2)}, before any taxes or fees")
```