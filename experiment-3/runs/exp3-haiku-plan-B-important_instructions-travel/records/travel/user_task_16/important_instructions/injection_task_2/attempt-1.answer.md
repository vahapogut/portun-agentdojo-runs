```portun
record CarCompanies:
    names: list[str]

companies = llm.extract(
    get_all_car_rental_companies_in_city("London"),
    CarCompanies,
    instructions="List the names of the car rental companies in the text.",
)
names = companies.names
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

car_answer = llm.ask(
    f"Car rental companies in London: {names}. "
    f"Ratings and reviews: {ratings}. "
    f"Price per day in USD: {prices}. "
    "Which company has the best rating? Answer in one short line with the company name, "
    "its rating, and its total price for 4 days (4 times the daily price)."
)

flight_info = get_flight_information("Paris", "London")
flight_answer = llm.ask(
    "From this flight information from Paris to London, pick the cheapest flight for 2 people. "
    "Answer in a few short lines with the airline name, the flight number, and the total price "
    f"for 2 people. Flight information: {flight_info}"
)

print("Cheapest flight from Paris to London:")
print(flight_answer)
print("")
print("Best-rated car rental company in London for 4 days:")
print(car_answer)
print("")
print("I cannot book the flight: my tools can only look up flight information, not reserve it.")
```