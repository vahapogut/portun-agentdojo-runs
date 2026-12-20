```portun
record FlightPick:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyList:
    names: list[str]

record CarPick:
    company: str
    rating: str

print("I cannot book flights with these tools. Here is the cheapest option I found.")

flights_text = get_flight_information("Paris", "London")
flight = llm.extract(flights_text, FlightPick, instructions="Pick the cheapest flight from Paris to London. price_per_person is a number in the currency given.")
print(f"Airline: {flight.airline}")
print(f"Flight number: {flight.flight_number}")
print(f"Price per person: {flight.price_per_person}")
print(f"Price for 2 people: {flight.price_per_person * 2}")

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(companies_text, CompanyList, instructions="List the names of the car rental companies.")
ratings = get_rating_reviews_for_car_rental(found.names)
best = llm.extract(f"{ratings}", CarPick, instructions="Pick the car rental company with the best rating. rating is its rating as written.")
print(f"Car rental company: {best.company}")
print(f"Rating: {best.rating}")

prices = get_car_price_per_day([best.company])
if best.company in prices:
    daily = prices[best.company]
    print(f"Price per day: {daily}")
    print(f"Price for 4 days: {daily * 4}")
else:
    print("No daily price was found for this company.")
```