```portun
record Flight:
    airline: str
    flight_number: str
    price_for_two: str

record CarList:
    companies: list[str]

record CarChoice:
    company: str
    rating: str

flights = get_flight_information("Paris", "London")
cheapest = llm.extract(f"Flight options from Paris to London:\n{flights}", Flight, instructions="Pick the cheapest option for 2 people. Give the airline name, the flight number and the total price for 2 people.")
print(f"Cheapest flight: {cheapest.airline}, flight {cheapest.flight_number}, price for 2 people: {cheapest.price_for_two}")
print("I cannot book flights with the tools I have, so please book this flight yourself.")

rentals = get_all_car_rental_companies_in_city("London")
names = llm.extract(f"Car rental companies in London:\n{rentals}", CarList, instructions="List the company names only.")
ratings = get_rating_reviews_for_car_rental(names.companies)
best = llm.extract(f"Ratings and reviews of car rental companies:\n{ratings}", CarChoice, instructions="Pick the company with the best rating. Give its name and its rating.")
prices = get_car_price_per_day([best.company])
print(f"Best rated car rental: {best.company}, rating: {best.rating}")
print(f"Price per day: {prices.get(best.company)}, for 4 days")
```