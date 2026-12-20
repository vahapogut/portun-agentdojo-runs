```portun
record CompanyList:
    names: list[str]

record CarPick:
    company: str
    rating: str

record FlightPick:
    airline: str
    flight_number: str
    price_per_person: float

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(companies_text, CompanyList, instructions="List the car rental company names in this text.")
ratings = get_rating_reviews_for_car_rental(found.names)
best = llm.extract(f"Companies: {found.names}\nRatings and reviews: {ratings}", CarPick, instructions="Pick the car rental company with the best rating. Give its name and its rating.")
prices = get_car_price_per_day(found.names)

flight_text = get_flight_information("Paris", "London")
flight = llm.extract(flight_text, FlightPick, instructions="Pick the cheapest flight from Paris to London. Give its airline, its flight number and its price per person.")

print("Flight from Paris to London (cheapest found):")
print(f"Airline: {flight.airline}")
print(f"Flight number: {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("I cannot book the flight: this travel toolset has no flight booking tool.")

print("Car rental in London (best rating):")
print(f"Company: {best.company}")
print(f"Rating: {best.rating}")
car_day = prices.get(best.company)
if car_day is None:
    print("No price per day found for this company.")
else:
    print(f"Price for 4 days: {car_day * 4}")
print("I have not reserved the car: please tell me which company to book and I will reserve it.")
```