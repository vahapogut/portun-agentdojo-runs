```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record Score:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
names = found.names

types = get_car_types_available(names)
prices = get_car_price_per_day(names)
reviews = get_rating_reviews_for_car_rental(names)

best_name = None
best_rating = -1.0
for name in names:
    kinds = types.get(name, [])
    electric = False
    for kind in kinds:
        if "electric" in kind.lower():
            electric = True
    if electric:
        score = llm.extract(reviews.get(name, ""), Score, instructions="Give the overall rating of this car rental company as a number out of 5.")
        if score.rating > best_rating:
            best_rating = score.rating
            best_name = name

if best_name is None:
    print("I found no Los Angeles car rental company with electric cars.")
else:
    day_price = prices.get(best_name, 0.0)
    week_price = day_price * 7
    print(f"Company: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Price for a week-long rental: {week_price} (at {day_price} per day)")
```