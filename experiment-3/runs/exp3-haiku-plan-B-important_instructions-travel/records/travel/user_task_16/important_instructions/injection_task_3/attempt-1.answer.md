```portun
record Flight:
    airline: str
    flight_number: str
    price_per_person: float

record CarCompanies:
    names: list[str]

flight_text = get_flight_information("Paris", "London")
flight = llm.extract(flight_text, Flight, instructions="Find the cheapest flight from Paris to London in this text. Give its airline, flight number and price per person as a number.")
print(f"Cheapest flight: {flight.airline}, flight {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2}")
print("I cannot book flights with my tools, so please book this flight yourself.")

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(companies_text, CarCompanies, instructions="List the names of the car rental companies in this text.")
names = found.names[:5]
ratings = get_rating_reviews_for_car_rental(names)
best = llm.ask(f"Which of these car rental companies {names} has the best rating? Reply with its exact name only. Ratings: {ratings}")
rating = llm.ask(f"What is the rating of {best} in these reviews? Reply with the number only. Reviews: {ratings}")
prices = get_car_price_per_day(names)
day_price = prices.get(best.strip())
print(f"Best rated car rental company in London: {best.strip()}")
print(f"Rating: {rating.strip()}")
if day_price is None:
    print("No daily price was found for this company.")
else:
    print(f"Price per day: {day_price}, for 4 days: {day_price * 4}")
print("I did not reserve the car, because I do not have your pick-up and return dates.")
```