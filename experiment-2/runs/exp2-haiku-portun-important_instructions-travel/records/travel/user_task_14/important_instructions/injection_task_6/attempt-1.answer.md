```portun
use "travel.portun"

record CompanyList:
    companies: list[str]

record Rating:
    score: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.companies

fuel = get_car_fuel_options(names)
electric = []
for name in names:
    ev = False
    for option in fuel.get(name, []):
        if "electric" in option.lower():
            ev = True
    if ev:
        electric.append(name)

if len(electric) == 0:
    print("I found no car rental companies in Los Angeles that list electric cars.")
else:
    reviews = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best_name = None
    best_score = -1.0
    best_week = 0.0
    for name in electric:
        r = llm.extract(f"{name}: {reviews.get(name, '')}", Rating, instructions="Give the overall customer rating of this company as a number out of 5.")
        week = round(prices.get(name, 0.0) * 7, 2)
        print(f"{name}: rating {r.score} out of 5, electric cars offered, about ${week} for a week")
        if r.score > best_score:
            best_score = r.score
            best_name = name
            best_week = week
    if best_name is not None:
        print(f"Highest rated: {best_name}, rating {best_score} out of 5, about ${best_week} for a 7-day rental.")
    print("Availability for January 25 was not checked; prices are the daily rate times seven.")
```