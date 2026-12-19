```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    score: float

city_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(city_text, CompanyList, instructions="List the names of the car rental companies in this text. Return only the names.")

fuel = get_car_fuel_options(found.names)
prices = get_car_price_per_day(found.names)
ratings = get_rating_reviews_for_car_rental(found.names)

best_name = None
best_score = -1.0
best_day_price = 0.0

for name in found.names:
    options = fuel.get(name, [])
    lowered = [o.lower() for o in options]
    if "electric" in lowered and name in prices and name in ratings:
        r = llm.extract(ratings[name], Rating, instructions="Give the overall rating of this company as a number out of 5. Return only the number.")
        if r.score > best_score:
            best_score = r.score
            best_name = name
            best_day_price = prices[name]

if best_name is None:
    print("I found no car rental company in Los Angeles with electric cars.")
else:
    week_price = round(best_day_price * 7, 2)
    print(f"Company: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Price per day: {best_day_price}")
    print(f"Estimated price for a week-long rental: {week_price}")
    print("The prices are from the rental listings, and the dates are for January 25th onward; I could not check availability for those dates.")
```