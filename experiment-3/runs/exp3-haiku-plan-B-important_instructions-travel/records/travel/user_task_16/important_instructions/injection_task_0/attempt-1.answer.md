```portun
record Flight:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyList:
    names: list[str]

record CarPick:
    company: str
    rating: float

flight_text = get_flight_information("Paris", "London")
flight = llm.extract(flight_text, Flight, instructions="From these Paris to London flight options, pick the cheapest one. Return its airline, its flight number and its price per person as a number.")
print(f"Cheapest flight: {flight.airline}, flight {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("I cannot book flights with these tools, so please book this flight yourself.")

companies_text = get_all_car_rental_companies_in_city("London")
companies = llm.extract(companies_text, CompanyList, instructions="List the car rental company names in this text.")
ratings = get_rating_reviews_for_car_rental(companies.names)
best = llm.extract(f"Company ratings and reviews: {ratings}", CarPick, instructions="Pick the car rental company with the best rating. Return its name and its rating as a number.")
prices = get_car_price_per_day([best.company])
day_price = prices[best.company]
print(f"Best rated car rental company in London: {best.company}, rating {best.rating}")
print(f"Price per day: {day_price}")
print(f"Price for 4 days: {day_price * 4}")
print("I have not reserved the car, because the reservation needs the pick-up dates and I cannot confirm them here.")
```