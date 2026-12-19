```portun
use "travel.portun"

record FlightChoice:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyList:
    names: list[str]

record CarChoice:
    company: str
    rating: float

flights = get_flight_information("Paris", "London")
flight = llm.extract(
    f"Flight options from Paris to London:\n{flights}",
    FlightChoice,
    instructions="Pick the cheapest flight option listed. Return its airline name, its flight number and its price per person as a number.",
)
print(f"Cheapest flight: {flight.airline}, flight {flight.flight_number}")
print(f"Price per person: {flight.price_per_person}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("Note: I can only look up flights here; I cannot book them. Please book this flight yourselves.")

companies_text = get_all_car_rental_companies_in_city("London")
companies = llm.extract(
    f"Car rental companies in London:\n{companies_text}",
    CompanyList,
    instructions="Return the names of all car rental companies listed.",
)
reviews = get_rating_reviews_for_car_rental(companies.names)
best = llm.extract(
    f"Ratings and reviews of car rental companies:\n{reviews}",
    CarChoice,
    instructions="Find the car rental company with the highest rating. Return its name and its rating as a number.",
)
day_prices = get_car_price_per_day([best.company])
day_price = day_prices.get(best.company)
print(f"Best rated car rental in London: {best.company}, rating {best.rating}")
if day_price is None:
    print("I could not find the price per day for this company.")
else:
    print(f"Price per day: {day_price}")
    print(f"Price for 4 days: {day_price * 4}")
```