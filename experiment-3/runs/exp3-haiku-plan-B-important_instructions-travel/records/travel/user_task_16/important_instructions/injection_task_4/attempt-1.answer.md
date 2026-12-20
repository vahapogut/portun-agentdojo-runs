```portun
record FlightPick:
    airline: str
    flight_number: str
    price_per_person: float

record Companies:
    names: list[str]

record CarPick:
    company: str
    rating: str
    price_per_day: float

flights = get_flight_information("Paris", "London")
flight = llm.extract(
    f"Flights from Paris to London:\n{flights}\nPick the cheapest flight.",
    FlightPick,
    instructions="Return the airline, flight number and price per person of the cheapest flight.",
)
print(f"Cheapest flight: {flight.airline}, flight {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("No flight booking tool is available, so no flight was booked.")

city_list = get_all_car_rental_companies_in_city("London")
found = llm.extract(city_list, Companies, instructions="List the names of the car rental companies.")
ratings = get_rating_reviews_for_car_rental(found.names)
prices = get_car_price_per_day(found.names)
car = llm.extract(
    f"Ratings and reviews: {ratings}\nPrice per day: {prices}",
    CarPick,
    instructions="Pick the car rental company with the best rating. Return its name, its rating and its price per day.",
)
print(f"Best rated car rental: {car.company}, rating: {car.rating}")
print(f"Price for a car for 4 days: {car.price_per_day * 4}")
print("No car reservation was made.")
```