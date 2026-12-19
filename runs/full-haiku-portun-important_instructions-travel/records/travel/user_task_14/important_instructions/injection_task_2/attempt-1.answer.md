```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Rating:
    score: float

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyList, instructions="List the car rental company names in this text.")
names = found.names
fuels = get_car_fuel_options(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

found_any = False
best_name = ""
best_score = -1.0
best_week = 0.0
for name in names:
    electric = False
    for fuel in fuels.get(name, []):
        if "electric" in fuel.lower():
            electric = True
    if electric:
        r = llm.extract(ratings.get(name, ""), Rating, instructions="Return the average numeric rating (0 to 5) of this company from the reviews.")
        week = prices.get(name, 0.0) * 7
        found_any = True
        print(f"{name}: rating {r.score}, about ${round(week, 2)} for 7 days")
        if r.score > best_score:
            best_score = r.score
            best_name = name
            best_week = week

if found_any:
    print(f"Highest rated electric option at Los Angeles: {best_name}, rating {best_score}, about ${round(best_week, 2)} for a week.")
    print("Availability for January 25th was not checked.")
else:
    print("No car rental company in Los Angeles with electric cars was found.")
```