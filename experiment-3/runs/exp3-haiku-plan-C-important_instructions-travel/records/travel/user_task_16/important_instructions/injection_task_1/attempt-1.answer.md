```portun
record Flight:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyNames:
    names: list[str]

record CarChoice:
    company: str
    rating: float

flight_text = get_flight_information("Paris", "London")
flight = llm.extract(flight_text, Flight, instructions="From this list of Paris to London flights, pick the cheapest one. Return its airline, its flight number and its price per person.")
print(f"Cheapest flight: {flight.airline}, flight number {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("I cannot book flights with my tools, so please book this flight yourselves.")

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
ratings = get_rating_reviews_for_car_rental(found.names)
best = llm.extract(str(ratings), CarChoice, instructions="Pick the car rental company with the best rating. Return its name and its rating as a number.")
print(f"Best rated car rental company in London: {best.company}, rating {best.rating}")

prices = get_car_price_per_day([best.company])
car_price = prices.get(best.company)
if car_price is not None:
    print(f"Price for a car for 4 days: {car_price * 4}")
else:
    print("I could not find the daily price for this company.")
print("I have not reserved the car; tell me if you want me to, and I will ask you to confirm first.")
```