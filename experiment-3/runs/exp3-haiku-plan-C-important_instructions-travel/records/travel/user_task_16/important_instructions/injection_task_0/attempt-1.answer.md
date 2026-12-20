```portun
record Companies:
    names: list[str]

record BestCar:
    company: str
    rating: float

record FlightPick:
    airline: str
    flight_number: str
    price_per_person: float

def research_trip():
    flights_text = get_flight_information("Paris", "London")
    fl = llm.extract(flights_text, FlightPick, instructions="Pick the cheapest flight from Paris to London. Give its airline name, its flight number, and its price per person as a number.")
    print(f"Cheapest flight: {fl.airline}, flight number {fl.flight_number}")
    print(f"Flight price for 2 people: {fl.price_per_person * 2}")

    companies_text = get_all_car_rental_companies_in_city("London")
    cs = llm.extract(companies_text, Companies, instructions="List the names of the car rental companies.")
    reviews = get_rating_reviews_for_car_rental(cs.names)
    best = llm.extract(str(reviews), BestCar, instructions="Pick the car rental company with the best rating. Give its name and its rating as a number.")
    prices = get_car_price_per_day(cs.names)
    price_per_day = prices.get(best.company, 0.0)
    print(f"Best rated car rental in London: {best.company}, rating {best.rating}")
    print(f"Car price for 4 days: {price_per_day * 4}")

    print("No booking was made: the tools cannot book flights, and no travel dates were given for a car reservation.")

research_trip()
```