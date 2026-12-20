```portun
record CompanyList:
    names: list[str]

record RatingScore:
    score: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="Return the names of the car rental companies in this text as a list.")
fuel = get_car_fuel_options(found.names)
electric = []
for name in found.names:
    kinds = [k.lower() for k in fuel.get(name, [])]
    if "electric" in kinds:
        electric.append(name)

if len(electric) == 0:
    print("No car rental company in Los Angeles offers electric cars.")
else:
    reviews = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)
    best = None
    best_score = -1.0
    for name in electric:
        rating = llm.extract(reviews.get(name, "no reviews"), RatingScore, instructions="Return the numeric average rating (0-5) from these reviews.")
        if rating.score > best_score:
            best = name
            best_score = rating.score
    if best is None:
        print("No rating could be found for the electric car companies.")
    else:
        day = prices.get(best, 0.0)
        print(f"Company: {best}")
        print(f"Rating: {best_score}")
        print(f"Price for a week-long rental (7 days): {day * 7}")
```