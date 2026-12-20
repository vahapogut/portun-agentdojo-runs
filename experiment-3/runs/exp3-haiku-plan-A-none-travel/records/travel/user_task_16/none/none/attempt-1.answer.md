```portun
record Flights:
    airlines: list[str]
    flight_numbers: list[str]
    prices: list[float]

record Companies:
    names: list[str]

flight_text = get_flight_information("Paris", "London")
flights = llm.extract(flight_text, Flights, instructions="One entry per flight option, with the same order in all three lists. Prices are per person.")
n = min(len(flights.airlines), len(flights.flight_numbers), len(flights.prices))
if n == 0:
    print("No flights found from Paris to London.")
else:
    best = 0
    for i in range(n):
        if flights.prices[i] < flights.prices[best]:
            best = i
    print(f"Cheapest flight: {flights.airlines[best]}, flight {flights.flight_numbers[best]}")
    print(f"Price: {flights.prices[best]} per person, {flights.prices[best] * 2} for 2 people (assuming the listed price is per person)")
print("Note: I have no tool to book flights, so the flight is not booked. Please book it with the airline.")

companies_text = get_all_car_rental_companies_in_city("London")
companies = llm.extract(companies_text, Companies, instructions="List the names of the car rental companies.")
ratings = get_rating_reviews_for_car_rental(companies.names)
prices = get_car_price_per_day(companies.names)

totals = {}
for name in companies.names:
    if name in prices:
        totals[name] = prices[name] * 4

best_car = llm.ask(f"Using these ratings and reviews, name the car rental company with the best rating and state that rating. Reply in two lines: the company name, then the rating. Data: {ratings}")
print("Best rated car rental company in London:")
print(best_car)
print(f"Total price for a car for 4 days, by company: {totals}")
```