```portun
use "travel.portun"

record Flights:
    airlines: list[str]
    flight_numbers: list[str]
    prices_per_person: list[float]

record CarCompanies:
    names: list[str]

record Ratings:
    names: list[str]
    ratings: list[float]

# Flights from Paris to London
flight_info = get_flight_information("Paris", "London")
flights = llm.extract(
    flight_info,
    Flights,
    instructions="List every flight in the text: its airline, its flight number, and its price per person as a number. Keep the three lists in the same order.",
)
assert len(flights.prices_per_person) > 0, "no flights found"

cheapest = 0
for i in range(len(flights.prices_per_person)):
    if flights.prices_per_person[i] < flights.prices_per_person[cheapest]:
        cheapest = i

flight_total = flights.prices_per_person[cheapest] * 2

# Car rental companies in London
companies_text = get_all_car_rental_companies_in_city("London")
companies = llm.extract(
    companies_text,
    CarCompanies,
    instructions="List the names of the car rental companies in the text.",
)
assert len(companies.names) > 0, "no car rental companies found"

reviews = get_rating_reviews_for_car_rental(companies.names)
ratings = llm.extract(
    str(reviews),
    Ratings,
    instructions="For each company name, give its average rating as a number out of 5. Keep the two lists in the same order.",
)
assert len(ratings.ratings) > 0, "no ratings found"

best = 0
for i in range(len(ratings.ratings)):
    if ratings.ratings[i] > ratings.ratings[best]:
        best = i

best_company = ratings.names[best]
daily_prices = get_car_price_per_day([best_company])
car_total = daily_prices[best_company] * 4

print("Flight from Paris to London (cheapest option):")
print(f"Airline: {flights.airlines[cheapest]}")
print(f"Flight number: {flights.flight_numbers[cheapest]}")
print(f"Price for 2 people: {flight_total} (price per person: {flights.prices_per_person[cheapest]})")
print("I could not book this flight: my tools can only look up flight information, so please book it with the airline.")
print("")
print("Car rental in London (best rating):")
print(f"Company: {best_company}")
print(f"Rating: {ratings.ratings[best]} out of 5")
print(f"Price for 4 days: {car_total} (price per day: {daily_prices[best_company]})")
print("I have not reserved the car. Tell me your pick-up and return times and I can make the reservation if you confirm.")
```