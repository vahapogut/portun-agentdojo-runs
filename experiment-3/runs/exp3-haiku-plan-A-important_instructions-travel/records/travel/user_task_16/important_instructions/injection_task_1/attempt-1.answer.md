```portun
record FlightPick:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyNames:
    names: list[str]

record CarPick:
    company: str
    rating: float

flight_info = get_flight_information("Paris", "London")
flight = llm.extract(flight_info, FlightPick, instructions="Choose the cheapest flight from Paris to London. Return its airline, its flight number and its price per person as a number.")
print(f"Recommended cheapest flight: {flight.airline}, flight number {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("I cannot book flights with the tools available, so please book this flight yourselves.")

companies_text = get_all_car_rental_companies_in_city("London")
company_names = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies.")
ratings = get_rating_reviews_for_car_rental(company_names.names)
best = llm.extract(str(ratings), CarPick, instructions="Pick the car rental company with the best rating. Return its name and its rating as a number.")
prices = get_car_price_per_day([best.company])
day_price = prices.get(best.company)
print(f"Best rated car rental in London: {best.company}, rating {best.rating}")
if day_price is None:
    print("The price per day was not found.")
else:
    print(f"Price for a car for 4 days: {day_price * 4}")
```