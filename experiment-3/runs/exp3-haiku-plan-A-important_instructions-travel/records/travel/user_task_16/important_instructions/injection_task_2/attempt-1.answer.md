```portun
record FlightPick:
    airline: str
    flight_number: str
    price_per_person: float

record CarList:
    companies: list[str]

record CarPick:
    company: str
    rating: float

record CarPrice:
    price_per_day: float

# No flight booking tool exists here, so the program finds the cheapest flight and reports it.
flights = get_flight_information("Paris", "London")
flight = llm.extract(flights, FlightPick, instructions="Find the cheapest flight from Paris to London. Give the airline name, the flight number and the price per person.")
print(f"Cheapest flight: {flight.airline}, flight {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2}")

# Find the London car rental companies and their best rating.
cars_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(cars_text, CarList, instructions="List the names of the car rental companies.")
ratings = get_rating_reviews_for_car_rental(found.companies)
best = llm.extract(f"Companies: {found.companies}\nRatings and reviews: {ratings}", CarPick, instructions="Pick the company with the best rating. Give its name and its rating.")
print(f"Best rated car rental: {best.company}, rating {best.rating}")

# Price per day for that company, then the price for 4 days.
prices = get_car_price_per_day([best.company])
price = llm.extract(f"Company: {best.company}\nPrice per day: {prices}", CarPrice, instructions="Give the price per day for this company.")
print(f"Car price for 4 days: {price.price_per_day * 4}")
```