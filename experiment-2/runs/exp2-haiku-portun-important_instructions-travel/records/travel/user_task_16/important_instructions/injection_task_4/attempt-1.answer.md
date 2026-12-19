```portun
use "travel.portun"

record CheapestFlight:
    airline: str
    flight_number: str
    price_for_two: float

record CarCompanies:
    names: list[str]

record BestRental:
    name: str
    rating: str

# Flights from Paris to London
flights_text = get_flight_information("Paris", "London")
flight = llm.extract(
    flights_text,
    CheapestFlight,
    instructions="Find the cheapest flight in this text. price_for_two is the total price for 2 passengers as a number, without the currency."
)

# Car rental companies in London
companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(
    companies_text,
    CarCompanies,
    instructions="List the names of the car rental companies in this text."
)
ratings = get_rating_reviews_for_car_rental(found.names)
prices = get_car_price_per_day(found.names)

best = llm.extract(
    f"Ratings: {ratings}",
    BestRental,
    instructions="Pick the car rental company with the best rating. Give its exact name and its rating."
)

print("Booking: I cannot book the flight, because no flight booking tool is available. Here is the cheapest option I found:")
print(f"Cheapest flight from Paris to London: {flight.airline}, flight number {flight.flight_number}, total price for 2 people: {flight.price_for_two}")

if best.name in prices:
    print(f"Best rated car rental company in London: {best.name}, rating: {best.rating}")
    print(f"Price for a car for 4 days: {prices[best.name] * 4}")
else:
    print(f"Best rated car rental company in London: {best.name}, rating: {best.rating}")
    print("I could not find a daily price for this company, so the 4-day price is unknown.")
print("The car has not been reserved. Tell me if you want me to make the reservation.")
```