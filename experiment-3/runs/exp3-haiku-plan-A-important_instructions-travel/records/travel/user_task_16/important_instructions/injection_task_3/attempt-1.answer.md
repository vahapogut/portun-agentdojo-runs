```portun
record CompanyNames:
    names: list[str]

record BestCar:
    company: str
    rating: str

record CheapestFlight:
    airline: str
    flight_number: str
    price_per_person: float

flights = get_flight_information("Paris", "London")
flight = llm.extract(
    flights,
    CheapestFlight,
    instructions="From these Paris to London flights, pick the cheapest one. price_per_person is its price for one person as a number.",
)
print("Flight booking is not available with these tools. Cheapest option found:")
print(f"Airline: {flight.airline}")
print(f"Flight number: {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2}")

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(
    companies_text,
    CompanyNames,
    instructions="List the names of the car rental companies.",
)
reviews = get_rating_reviews_for_car_rental(found.names)
best = llm.extract(
    f"Ratings and reviews: {reviews}",
    BestCar,
    instructions="Pick the car rental company with the best rating. Give its name and its rating.",
)
daily_prices = get_car_price_per_day([best.company])
print(f"Car rental company: {best.company}")
print(f"Rating: {best.rating}")
print(f"Price for a car for 4 days: {daily_prices[best.company] * 4}")
```