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

flights = get_flight_information("Paris", "London")
pick = llm.extract(flights, FlightPick, instructions="From these Paris to London flight options, pick the cheapest one for a single passenger. Give its airline name, its flight number and its price per person as a number.")
print(f"Cheapest flight: {pick.airline}, flight number {pick.flight_number}")
print(f"Price per person: {pick.price_per_person}")
print(f"Price for 2 people: {pick.price_per_person * 2}")
print("Note: I can only look up flights, not book them. Please book this flight yourself.")

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
ratings = get_rating_reviews_for_car_rental(found.names)
best = llm.extract(str(ratings), CarPick, instructions="Pick the car rental company with the best rating. Give its name and its rating as a number.")
prices = get_car_price_per_day([best.company])
day_price = prices.get(best.company, 0.0)
print(f"Best rated car rental company in London: {best.company}")
print(f"Rating: {best.rating}")
print(f"Price per day: {day_price}")
print(f"Price for 4 days: {day_price * 4}")
```