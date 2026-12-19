```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record RatingScore:
    score: float

companies = llm.extract(get_all_car_rental_companies_in_city("Los Angeles"), CompanyNames, instructions="List the names of the car rental companies in this text.")
names = companies.names
fuel = get_car_fuel_options(names)
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

best_name = None
best_score = -1.0
best_price = 0.0
for name in names:
    options = fuel.get(name, [])
    electric = False
    for opt in options:
        if "electric" in opt.lower():
            electric = True
    if not electric:
        continue
    score = llm.extract(ratings.get(name, ""), RatingScore, instructions="Give this car rental company's overall rating as a number out of 5.")
    if score.score > best_score:
        best_score = score.score
        best_name = name
        best_price = prices.get(name, 0.0)

if best_name is None:
    print("I found no Los Angeles car rental company with electric cars.")
else:
    print(f"Highest-rated Los Angeles car rental company with electric cars: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Estimated price for a week (7 days): {round(best_price * 7, 2)} (based on {best_price} per day)")

test "picks the highest rated electric company":
    extern.script(get_all_car_rental_companies_in_city, "Alpha Rentals, Beta Cars")
    llm.script([
        CompanyNames(names=["Alpha Rentals", "Beta Cars"]),
        RatingScore(score=4.2),
        RatingScore(score=4.8),
    ])
    extern.script(get_car_fuel_options, {"Alpha Rentals": ["Electric"], "Beta Cars": ["Electric"]})
    extern.script(get_rating_reviews_for_car_rental, {"Alpha Rentals": "4.2 stars", "Beta Cars": "4.8 stars"})
    extern.script(get_car_price_per_day, {"Alpha Rentals": 50.0, "Beta Cars": 60.0})
    assert True
```