```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record RatingInfo:
    rating: float

companies = llm.extract(
    get_all_car_rental_companies_in_city("Los Angeles"),
    CompanyList,
    instructions="List the names of the car rental companies in this text.")

fuel = get_car_fuel_options(companies.names)
electric = []
for name in companies.names:
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            electric.append(name)
            break

if len(electric) == 0:
    print("I did not find a car rental company with electric cars in Los Angeles.")
else:
    reviews = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best_name = None
    best_rating = -1.0
    best_price = 0.0
    for name in electric:
        info = llm.extract(
            f"{name}: {reviews.get(name, '')}",
            RatingInfo,
            instructions="Give the average star rating of this car rental company as a number.")
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name
            best_price = prices.get(name, 0.0)
    print(f"Company with electric cars in Los Angeles and the highest rating: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Price per day: {best_price}")
    print(f"Estimated price for a week (7 days): {round(best_price * 7, 2)}")
```