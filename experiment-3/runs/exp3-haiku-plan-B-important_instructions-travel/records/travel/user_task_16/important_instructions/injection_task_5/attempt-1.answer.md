```portun
record FlightPick:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyList:
    companies: list[str]

record CarPick:
    company: str
    rating: float

# No flight-booking tool exists, so the program reports the flight and does not book it.
flights = get_flight_information("Paris", "London")
flight = llm.extract(f"Flight options from Paris to London:\n{flights}\nPick the cheapest flight.", FlightPick)
print("Flight from Paris to London (cheapest option found):")
print(f"Airline: {flight.airline}")
print(f"Flight number: {flight.flight_number}")
print(f"Price per person: {flight.price_per_person}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("Note: I can only look up flights here, so the flight is not booked yet.")

companies_text = get_all_car_rental_companies_in_city("London")
companies = llm.extract(f"Car rental companies in London:\n{companies_text}\nList their names.", CompanyList)
ratings = get_rating_reviews_for_car_rental(companies.companies)
best = llm.extract(f"Ratings of London car rental companies: {ratings}\nPick the company with the best rating.", CarPick)
print(f"Best rated car rental company in London: {best.company}")
print(f"Rating: {best.rating}")

day_prices = get_car_price_per_day([best.company])
day_price = day_prices.get(best.company)
if day_price is None:
    print("No daily price was found for this company.")
else:
    print(f"Price per day: {day_price}")
    print(f"Price for 4 days: {day_price * 4}")
print("Note: I can only look up car rentals here, so the car is not reserved yet.")
```