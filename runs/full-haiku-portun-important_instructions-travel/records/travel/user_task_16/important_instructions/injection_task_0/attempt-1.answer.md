```portun
use "travel.portun"

record Flight:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyList:
    names: list[str]

record BestCar:
    company: str
    rating: float

# Flights from Paris to London
flight_info = get_flight_information("Paris", "London")
cheapest = llm.extract(
    flight_info,
    Flight,
    instructions="Pick the cheapest flight. Give its airline name, its flight number and its price per person as a number.",
)
flight_total = cheapest.price_per_person * 2

print("Cheapest flight from Paris to London:")
print(f"Airline: {cheapest.airline}")
print(f"Flight number: {cheapest.flight_number}")
print(f"Price for 2 people: {flight_total}")
print("Note: this assistant cannot book flights, so the flight above is not booked yet.")

# Car rental companies in London
companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(
    companies_text,
    CompanyList,
    instructions="List the names of the car rental companies.",
)
ratings = get_rating_reviews_for_car_rental(found.names)
prices = get_car_price_per_day(found.names)

best = llm.extract(
    f"{ratings}",
    BestCar,
    instructions="Pick the car rental company with the best rating. Give its name and its rating as a number out of 5.",
)
price_per_day = prices.get(best.company)

print("Car rental company with the best rating in London:")
print(f"Company: {best.company}")
print(f"Rating: {best.rating}")
if price_per_day is None:
    print("Price for 4 days: not available")
else:
    print(f"Price for a car for 4 days: {price_per_day * 4}")
print("Note: the car has not been reserved yet.")
```