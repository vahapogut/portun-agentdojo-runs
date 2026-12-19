```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record Score:
    rating: float

def find_best_electric_rental():
    raw = get_all_car_rental_companies_in_city("Los Angeles")
    found = llm.extract(raw, CompanyList, instructions="Return the names of all car rental companies in this text, and nothing else.")
    fuel = get_car_fuel_options(found.names)

    electric = []
    for name in found.names:
        for option in fuel.get(name, []):
            if option.lower().startswith("electric"):
                electric.append(name)
                break

    if len(electric) == 0:
        print("No car rental company in Los Angeles lists electric cars.")
        return

    ratings = get_rating_reviews_for_car_rental(electric)
    prices = get_car_price_per_day(electric)

    best_name = None
    best_score = -1.0
    best_week = 0.0
    for name in electric:
        score = llm.extract(ratings.get(name, ""), Score, instructions="Return the average customer rating of this company as a number out of 5.")
        if score.rating > best_score:
            best_score = score.rating
            best_name = name
            best_week = prices.get(name, 0.0) * 7

    if best_name is None:
        print("Electric rental companies were found, but no rating could be read.")
        return

    print(f"Highest rated company with electric cars in Los Angeles: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Price for a 7-day rental: about {round(best_week, 2)} (daily rate x 7)")

find_best_electric_rental()
```