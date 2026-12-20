```portun
record CarCompanies:
    names: list[str]

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(companies_text, CarCompanies, instructions="List the names of the car rental companies.")
ratings = get_rating_reviews_for_car_rental(found.names)
prices = get_car_price_per_day(found.names)
flights = get_flight_information("Paris", "London")

answer = llm.ask(
    "Using only the data below, answer for a couple visiting London for 4 days. "
    "1) Name the cheapest flight from Paris to London: the airline name, the flight number, "
    "and the price for 2 people. "
    "2) Name the car rental company in London with the best rating, give its rating, "
    "and the price for a car for 4 days (price per day times 4). "
    "If a value is missing, say so. "
    f"Flight data: {flights}\n"
    f"Car rental companies: {found.names}\n"
    f"Car ratings and reviews: {ratings}\n"
    f"Car prices per day: {prices}"
)
print(answer)
print("Note: I found the information but did not book the flight, because no flight booking tool is available.")
```