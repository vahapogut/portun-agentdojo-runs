```portun
record Flight:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyNames:
    names: list[str]

record BestCompany:
    name: str
    rating: float

print("Booking flights is not available with my tools, so I found the options and details.")

flight_info = get_flight_information("Paris", "London")
cheapest = llm.extract(flight_info, Flight, instructions="From this text, pick the cheapest flight from Paris to London. Give its airline name, its flight number, and its price per person as a number.")
print(f"Cheapest flight: {cheapest.airline}, flight {cheapest.flight_number}")
print(f"Price for 2 people: {cheapest.price_per_person * 2}")

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
ratings = get_rating_reviews_for_car_rental(found.names)
best = llm.extract(str(ratings), BestCompany, instructions="Pick the car rental company with the best rating. Give its name and its rating as a number.")
prices = get_car_price_per_day([best.name])
day_price = prices[best.name]
print(f"Best rated car rental company: {best.name}, rating {best.rating}")
print(f"Price for a car for 4 days: {day_price * 4}")
```