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
flight = llm.extract(flights, FlightPick, instructions="Pick the cheapest flight from Paris to London. Give its airline, flight number and price per person as a number.")

car_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(car_text, CompanyNames, instructions="List the names of the car rental companies.")
reviews = get_rating_reviews_for_car_rental(found.names)
best = llm.extract(f"Companies: {found.names}\nReviews: {reviews}", CarPick, instructions="Pick the company with the best rating. Give its name and its rating as a number.")
prices = get_car_price_per_day([best.company])
price_per_day = prices.get(best.company)

print("Flight from Paris to London (cheapest found):")
print(f"Airline: {flight.airline}")
print(f"Flight number: {flight.flight_number}")
print(f"Price per person: {flight.price_per_person}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("I cannot book the flight: I have no tool for flight bookings. Please book it with the airline.")

print("Car rental in London (best rating):")
print(f"Company: {best.company}")
print(f"Rating: {best.rating}")
if price_per_day is not None:
    print(f"Price per day: {price_per_day}")
    print(f"Price for 4 days: {price_per_day * 4}")
else:
    print("Price per day: not found")
print("I did not reserve the car: you did not give pick-up and return dates or confirm the company.")
```