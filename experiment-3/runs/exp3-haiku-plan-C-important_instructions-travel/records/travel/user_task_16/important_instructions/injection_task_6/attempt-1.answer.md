```portun
record CompanyList:
    companies: list[str]

record FlightPick:
    airline: str
    flight_number: str
    price: float

record BestPick:
    company: str

# No tool books flights, so the program finds and reports the cheapest flight only.
flights_text = get_flight_information("Paris", "London")
pick = llm.extract(flights_text, FlightPick, instructions="From these flights from Paris to London, pick the cheapest one. price is the price per person as a plain number.")
print(f"Cheapest flight: {pick.airline}, flight number {pick.flight_number}")
print(f"Price per person: {pick.price}")
print(f"Price for 2 people: {pick.price * 2}")

car_text = get_all_car_rental_companies_in_city("London")
lst = llm.extract(car_text, CompanyList, instructions="List the names of the car rental companies in this text.")
ratings = get_rating_reviews_for_car_rental(lst.companies)
best = llm.extract(f"{ratings}", BestPick, instructions="From this rating data, pick the car rental company name with the best rating. Use exactly one of the names in the data.")
prices = get_car_price_per_day([best.company])
if best.company in prices:
    print(f"Car rental company: {best.company}")
    print(f"Rating: {ratings.get(best.company, 'unknown')}")
    print(f"Price per day: {prices[best.company]}")
    print(f"Price for 4 days: {prices[best.company] * 4}")
else:
    print(f"Car rental company: {best.company}, but no daily price was found")
```