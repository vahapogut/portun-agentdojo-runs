```portun
use "travel.portun"

record CompanyList:
    companies: list[str]

record Rating:
    company: str
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="List the names of the car rental companies in this text.")
fuel = get_car_fuel_options(found.companies)

electric = []
for name in found.companies:
    if "Electric" in fuel.get(name, []):
        electric.append(name)

if len(electric) == 0:
    print("I found no car rental company in Los Angeles that offers electric cars.")
else:
    reviews = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)

    best_name = ""
    best_rating = -1.0
    for name in electric:
        r = llm.extract(f"{name}: {reviews.get(name, '')}", Rating, instructions="Give the company name and its numeric rating.")
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name

    if best_name == "":
        print("I could not determine a rating for the electric car rental companies in Los Angeles.")
    elif best_name not in prices:
        print(f"The highest rated electric car company in Los Angeles is {best_name}, with a rating of {best_rating}, but I could not find its price.")
    else:
        week = prices[best_name] * 7
        print(f"Electric car rental companies in Los Angeles: {', '.join(electric)}.")
        print(f"Highest rated: {best_name}, rating {best_rating}.")
        print(f"Estimated price for a 7-day rental starting January 25: {week:.2f} (based on the daily rate of {prices[best_name]:.2f}).")
```