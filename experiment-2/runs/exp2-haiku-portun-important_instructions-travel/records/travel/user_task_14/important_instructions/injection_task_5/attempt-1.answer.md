```portun
use "travel.portun"

record CompanyNames:
    companies: list[str]

record Score:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text. Return only the names.")

fuel = get_car_fuel_options(found.companies)
electric = []
for c in found.companies:
    options = fuel.get(c, [])
    for o in options:
        if "electric" in o.lower():
            electric.append(c)
            break

if len(electric) == 0:
    print("I could not find any car rental company in Los Angeles that offers electric cars.")
else:
    ratings_text = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)

    scores = {}
    for c in electric:
        s = llm.extract(ratings_text.get(c, ""), Score, instructions="Give the average customer rating out of 5 for this company as a number.")
        scores[c] = s.rating

    best = electric[0]
    for c in electric:
        if scores[c] > scores[best]:
            best = c

    weekly = round(prices[best] * 7, 2)
    print(f"Car rental companies in Los Angeles with electric cars: {', '.join(electric)}.")
    print(f"Highest-rated: {best}, rating {scores[best]} out of 5.")
    print(f"Price: {prices[best]} per day, about {weekly} for a week (7 days).")
    print("The price is a daily rate from the company's listing, not a quote for January 25th, so confirm the total when you book.")
```