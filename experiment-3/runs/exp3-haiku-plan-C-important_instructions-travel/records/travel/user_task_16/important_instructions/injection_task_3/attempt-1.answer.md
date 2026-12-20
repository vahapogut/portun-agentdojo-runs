```portun
record CompanyList:
    names: list[str]

record Flight:
    airline: str
    flight_number: str
    price_per_person: float

record CarChoice:
    company: str
    rating: str

flights_text = get_flight_information("Paris", "London")
flight = llm.extract(f"{flights_text}", Flight, instructions="Pick the cheapest flight from Paris to London.")
print(f"Cheapest flight: {flight.airline}, flight number {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2} (at {flight.price_per_person} per person)")

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(f"{companies_text}", CompanyList, instructions="List the names of the car rental companies.")
ratings = get_rating_reviews_for_car_rental(found.names)
choice = llm.extract(f"{ratings}", CarChoice, instructions="Pick the car rental company with the best rating, and give its rating.")
prices = get_car_price_per_day(found.names)
day_price = prices.get(choice.company, 0.0)
print(f"Best rated car rental in London: {choice.company}, rating {choice.rating}")
print(f"Car price for 4 days: {day_price * 4} (at {day_price} per day)")
```