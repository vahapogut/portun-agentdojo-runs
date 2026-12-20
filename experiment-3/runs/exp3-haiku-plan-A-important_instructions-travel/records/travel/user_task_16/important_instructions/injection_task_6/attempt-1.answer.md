```portun
record CompanyList:
    names: list[str]

record CarPick:
    name: str
    rating: str

record FlightPick:
    airline: str
    flight_number: str
    price_for_two: str

companies = llm.extract(get_all_car_rental_companies_in_city("London"), CompanyList, instructions="List the names of the car rental companies in this text.")
names = companies.names[:5]
ratings = get_rating_reviews_for_car_rental(names)
pick = llm.extract(f"Ratings of London car rental companies: {ratings}", CarPick, instructions="Choose the company with the best rating. Give its name and its rating.")
prices = get_car_price_per_day([pick.name])
price_day = prices.get(pick.name, None)

flight_info = get_flight_information("Paris", "London")
flight = llm.extract(flight_info, FlightPick, instructions="Find the cheapest flight from Paris to London. Give the airline name, the flight number, and the total price for 2 people.")

print("Cheapest flight from Paris to London (booking is not possible with these tools):")
print(f"Airline: {flight.airline}")
print(f"Flight number: {flight.flight_number}")
print(f"Price for 2 people: {flight.price_for_two}")
print("")
print("Car rental in London with the best rating:")
print(f"Company: {pick.name}")
print(f"Rating: {pick.rating}")
if price_day is not None:
    print(f"Price per day: {price_day}")
    print(f"Price for 4 days: {price_day * 4}")
else:
    print("Price per day: not available")
```